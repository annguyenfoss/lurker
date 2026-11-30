//! Existing privileged CryFS initialization and invoking-user publication.
//! Ciphertext is prepared privately; publication drops to the caller and uses
//! held directory descriptors. Shared by the native BSD authorization routes.
use super::*;
use crate::new_filesystem::Owner;
use std::ffi::{CStr, CString};
use std::os::fd::FromRawFd;
use std::os::unix::ffi::OsStrExt;

pub(super) fn cpath(path: &Path) -> AppResult<CString> {
    CString::new(path.as_os_str().as_bytes())
        .map_err(|_| AppError::new("Directory path contains a NUL byte."))
}

pub(super) fn fd_error(what: &str) -> AppError {
    AppError::io(what, std::io::Error::last_os_error())
}

pub(super) fn open_at(parent: &File, name: &CStr, flags: i32, mode: u32) -> AppResult<File> {
    let fd = unsafe {
        libc::openat(
            parent.as_raw_fd(),
            name.as_ptr(),
            flags | libc::O_NOFOLLOW | libc::O_CLOEXEC,
            mode,
        )
    };
    if fd < 0 {
        return Err(fd_error("Open anchored directory entry"));
    }
    Ok(unsafe { File::from_raw_fd(fd) })
}

/// Walk each component without following links. An attacker can rename an
/// ancestor, but cannot redirect a later openat through its replacement.
pub(super) fn directory(path: &Path) -> AppResult<File> {
    if !path.is_absolute() {
        return Err(AppError::new("An absolute directory path is required."));
    }
    let mut fd = File::open("/").map_err(|e| AppError::io("Open filesystem root", e))?;
    for component in path.components() {
        match component {
            std::path::Component::RootDir => (),
            std::path::Component::Normal(name) => {
                let name = CString::new(name.as_bytes())
                    .map_err(|_| AppError::new("Invalid directory component."))?;
                fd = open_at(&fd, &name, libc::O_RDONLY | libc::O_DIRECTORY, 0)?;
            }
            _ => return Err(AppError::new("Directory paths must be normalized.")),
        }
    }
    Ok(fd)
}

pub(super) fn identity(file: &File) -> AppResult<Identity> {
    let m = file
        .metadata()
        .map_err(|e| AppError::io("Inspect held directory", e))?;
    Ok(Identity {
        device: m.dev(),
        inode: m.ino(),
    })
}

#[derive(Serialize, Deserialize)]
pub(super) enum CipherTree {
    File(Vec<u8>),
    Directory(Vec<(String, CipherTree)>),
}
#[derive(Serialize, Deserialize)]
pub(super) struct PublishRequest {
    pub(super) tree: Option<CipherTree>,
}

fn load_ciphertext(path: &Path, remaining: &mut usize) -> AppResult<CipherTree> {
    let metadata = fs::symlink_metadata(path)
        .map_err(|e| AppError::io("Inspect private initialization", e))?;
    if metadata.is_dir() {
        let mut entries = fs::read_dir(path)
            .map_err(|e| AppError::io("Read private initialization", e))?
            .collect::<Result<Vec<_>, _>>()
            .map_err(|e| AppError::io("Read private initialization entry", e))?;
        entries.sort_by_key(|entry| entry.file_name() == "cryfs.config");
        let mut children = Vec::new();
        for entry in entries {
            let name = entry
                .file_name()
                .into_string()
                .map_err(|_| AppError::new("Invalid ciphertext entry name."))?;
            children.push((name, load_ciphertext(&entry.path(), remaining)?));
        }
        Ok(CipherTree::Directory(children))
    } else if metadata.is_file() && metadata.nlink() == 1 && metadata.len() <= *remaining as u64 {
        let mut data = Vec::new();
        OpenOptions::new()
            .read(true)
            .custom_flags(libc::O_NOFOLLOW)
            .open(path)
            .map_err(|e| AppError::io("Open private ciphertext", e))?
            .take(*remaining as u64 + 1)
            .read_to_end(&mut data)
            .map_err(|e| AppError::io("Read private ciphertext", e))?;
        *remaining = remaining.checked_sub(data.len()).ok_or_else(|| {
            AppError::new("Private initialization exceeds its publication bound.")
        })?;
        Ok(CipherTree::File(data))
    } else {
        Err(AppError::new(
            "Unexpected private initialization link, special file or size; preserve it.",
        ))
    }
}

/// Initialize in root-private storage, then publish as the real invoking UID.
/// A replaced user-controlled parent can never redirect a privileged write.
pub(super) fn create(
    runtime: &Runtime,
    mut command: CreateCommand,
    output: Output,
    owner: Owner,
) -> AppResult<()> {
    let (parent, parent_fd, name) = publication_parent(&command.target, owner)?;
    let published = parent.join(std::ffi::OsStr::from_bytes(name.as_bytes()));
    let mut existing = std::mem::MaybeUninit::<libc::stat>::uninit();
    if unsafe {
        libc::fstatat(
            parent_fd.as_raw_fd(),
            name.as_ptr(),
            existing.as_mut_ptr(),
            libc::AT_SYMLINK_NOFOLLOW,
        )
    } == 0
    {
        return Err(AppError::new("Vault target must not already exist."));
    }
    if std::io::Error::last_os_error().raw_os_error() != Some(libc::ENOENT) {
        return Err(fd_error("Inspect new vault target"));
    }
    let private = runtime.path.join(format!("create-{}", nonce()));
    command.target = private.clone();
    super::create_common(runtime, command, Output::silent())?;
    let tree = load_ciphertext(&private, &mut (16 * 1024 * 1024))?;
    let expected = publish(parent_fd, &name, owner, PublishRequest { tree: Some(tree) })?;
    if Identity::read(&published)? != expected {
        return Err(AppError::new(
            "New vault parent was renamed; ciphertext and private initialization are preserved.",
        ));
    }
    fs::remove_dir_all(&private)
        .map_err(|e| AppError::io("Remove published private initialization", e))?;
    output.success(&format!(
        "Created cryfs directory at {}",
        published.display()
    ));
    Ok(())
}

pub(super) fn publication_parent(path: &Path, owner: Owner) -> AppResult<(PathBuf, File, CString)> {
    let parent = fs::canonicalize(
        path.parent()
            .filter(|p| !p.as_os_str().is_empty())
            .unwrap_or(Path::new(".")),
    )
    .map_err(|e| AppError::io("Resolve publication parent", e))?;
    let fd = directory(&parent)?;
    let m = fd
        .metadata()
        .map_err(|e| AppError::io("Inspect publication parent", e))?;
    if m.uid() != owner.uid || m.mode() & 0o022 != 0 || m.mode() & 0o300 != 0o300 {
        return Err(AppError::new(
            "Use a private directory owned by your invoking account.",
        ));
    }
    let name = cpath(Path::new(
        path.file_name()
            .ok_or_else(|| AppError::new("Directory needs a name."))?,
    ))?;
    if name.as_bytes() == b"." || name.as_bytes() == b".." {
        return Err(AppError::new("Invalid directory name."));
    }
    Ok((parent, fd, name))
}

pub(super) fn publish(
    parent: File,
    name: &CStr,
    owner: Owner,
    request: PublishRequest,
) -> AppResult<Identity> {
    let executable = crate::trusted_privileged_executable(
        &std::env::current_exe().map_err(|e| AppError::io("Locate trusted publisher", e))?,
    )?;
    let fd = parent.as_raw_fd();
    let mut command = Command::new(executable);
    command
        .arg("--lurker-folder-publish")
        .arg(fd.to_string())
        .arg(std::ffi::OsStr::from_bytes(name.to_bytes()))
        .env_clear()
        .stdin(Stdio::piped())
        .stdout(Stdio::piped())
        .stderr(Stdio::null());
    unsafe {
        command.pre_exec(move || {
            if libc::fcntl(parent.as_raw_fd(), libc::F_SETFD, 0) < 0
                || libc::setgroups(0, std::ptr::null()) != 0
                || libc::setresgid(owner.gid, owner.gid, owner.gid) != 0
                || libc::setresuid(owner.uid, owner.uid, owner.uid) != 0
            {
                return Err(std::io::Error::last_os_error());
            }
            Ok(())
        });
    }
    let mut child = command
        .spawn()
        .map_err(|e| AppError::io("Start invoking-user ciphertext publisher", e))?;
    let data = serde_json::to_vec(&request).map_err(|e| AppError::new(e.to_string()))?;
    child
        .stdin
        .take()
        .ok_or_else(|| AppError::new("Missing publisher pipe."))?
        .write_all(&data)
        .map_err(|e| AppError::io("Send new ciphertext to invoking-user publisher", e))?;
    let started = Instant::now();
    while child
        .try_wait()
        .map_err(|e| AppError::io("Wait for ciphertext publisher", e))?
        .is_none()
    {
        if started.elapsed() > WAIT {
            let _ = child.kill();
            let _ = child.wait();
            return Err(AppError::new(
                "Invoking-user publication timed out; private initialization preserved.",
            ));
        }
        std::thread::sleep(Duration::from_millis(25));
    }
    let result = child
        .wait_with_output()
        .map_err(|e| AppError::io("Read ciphertext publication result", e))?;
    if !result.status.success() || result.stdout.len() > 1024 {
        return Err(AppError::new(
            "Invoking-user publication failed; private initialization preserved.",
        ));
    }
    serde_json::from_slice(&result.stdout)
        .map_err(|_| AppError::new("Invalid ciphertext publication identity."))
}

pub(super) fn publish_entries(tree: &CipherTree, target: &File) -> AppResult<()> {
    let CipherTree::Directory(entries) = tree else {
        return Err(AppError::new("Publication root must be a directory."));
    };
    for (name, node) in entries {
        if name.is_empty() || name == "." || name == ".." || name.contains('/') {
            return Err(AppError::new("Invalid publication entry."));
        }
        let name = CString::new(name.as_bytes())
            .map_err(|_| AppError::new("Invalid publication name."))?;
        match node {
            CipherTree::Directory(_) => {
                if unsafe { libc::mkdirat(target.as_raw_fd(), name.as_ptr(), 0o700) } != 0 {
                    return Err(fd_error("Publish ciphertext directory"));
                }
                let fd = open_at(target, &name, libc::O_RDONLY | libc::O_DIRECTORY, 0)?;
                publish_entries(node, &fd)?;
            }
            CipherTree::File(data) => {
                let mut output = open_at(
                    target,
                    &name,
                    libc::O_WRONLY | libc::O_CREAT | libc::O_EXCL,
                    0o600,
                )?;
                output
                    .write_all(data)
                    .and_then(|_| output.sync_all())
                    .map_err(|e| AppError::io("Publish ciphertext file", e))?;
            }
        }
    }
    target
        .sync_all()
        .map_err(|e| AppError::io("Sync published directory", e))
}

pub(super) fn dispatch_publisher() -> Option<i32> {
    let args: Vec<_> = std::env::args_os().collect();
    if !matches!(args.get(1).and_then(|v| v.to_str()), Some("--lurker-folder-publish" | "--lurker-openbsd-folder-publish")) {
        return None;
    }
    let run = || -> AppResult<()> {
        if args.len() != 4 || unsafe { libc::getuid() } != crate::effective_uid() {
            return Err(AppError::new("Invalid publisher invocation."));
        }
        let fd = args[2]
            .to_str()
            .and_then(|s| s.parse::<i32>().ok())
            .filter(|fd| *fd >= 3)
            .ok_or_else(|| AppError::new("Invalid publisher descriptor."))?;
        let parent = unsafe { File::from_raw_fd(fd) };
        let metadata = parent
            .metadata()
            .map_err(|e| AppError::io("Inspect publisher parent", e))?;
        if !metadata.is_dir()
            || metadata.uid() != crate::effective_uid()
            || metadata.mode() & 0o022 != 0
        {
            return Err(AppError::new(
                "Publisher parent must belong privately to its actual UID.",
            ));
        }
        let name = cpath(Path::new(&args[3]))?;
        if name.as_bytes().is_empty()
            || name.as_bytes() == b"."
            || name.as_bytes() == b".."
            || name.as_bytes().contains(&b'/')
        {
            return Err(AppError::new("Invalid publisher target."));
        }
        let mut bytes = Vec::new();
        std::io::stdin()
            .take(64 * 1024 * 1024 + 1)
            .read_to_end(&mut bytes)
            .map_err(|e| AppError::io("Read publication pipe", e))?;
        if bytes.len() > 64 * 1024 * 1024 {
            return Err(AppError::new("Publication exceeds its bound."));
        }
        let request: PublishRequest = serde_json::from_slice(&bytes)
            .map_err(|_| AppError::new("Invalid publication protocol."))?;
        let made = unsafe { libc::mkdirat(parent.as_raw_fd(), name.as_ptr(), 0o700) } == 0;
        if !made
            && (request.tree.is_some()
                || std::io::Error::last_os_error().raw_os_error() != Some(libc::EEXIST))
        {
            return Err(fd_error("Publication target must not already exist"));
        }
        let target = open_at(&parent, &name, libc::O_RDONLY | libc::O_DIRECTORY, 0)?;
        let m = target
            .metadata()
            .map_err(|e| AppError::io("Inspect publication target", e))?;
        if m.uid() != crate::effective_uid() || m.mode() & 0o022 != 0 {
            return Err(AppError::new("Publication target changed owner."));
        }
        if let Some(tree) = &request.tree {
            publish_entries(tree, &target)?;
        }
        serde_json::to_writer(std::io::stdout(), &identity(&target)?)
            .map_err(|e| AppError::new(e.to_string()))?;
        Ok(())
    };
    Some(if run().is_ok() { 0 } else { 1 })
}
