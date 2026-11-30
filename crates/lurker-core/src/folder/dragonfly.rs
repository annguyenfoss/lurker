//! Ordinary DragonFly process and cached mount observations through the private
//! native-header binding. Root callers execute only administrator-owned tools.
use super::*;
use crate::new_filesystem::{self, Owner};
use std::ffi::CString;
use std::os::fd::FromRawFd;
use std::os::unix::ffi::OsStrExt;
mod close;
pub(super) use close::{observation, previous_boot, startup_failed_without_mount, unmount};

fn native_command() -> AppResult<Command> {
    let mut command = Command::new(native_tool()?);
    command
        .env_clear()
        .env("PATH", "/sbin:/bin:/usr/sbin:/usr/bin:/usr/local/bin")
        .env("LC_ALL", "C")
        .stdin(Stdio::null());
    Ok(command)
}

fn native_tool() -> AppResult<PathBuf> {
    let path = private_program("lurker-dragonfly-native")?;
    if crate::effective_uid() == 0 {
        crate::trusted_privileged_executable(&path)
    } else {
        Ok(path)
    }
}

fn query<T: serde::de::DeserializeOwned>(args: &[&str]) -> AppResult<T> {
    let output = native_command()?
        .args(args)
        .output()
        .map_err(|e| AppError::io("Cannot inspect native directory ownership", e))?;
    if !output.status.success() || output.stdout.len() > 1024 * 1024 {
        return Err(AppError::new(
            "Native directory ownership inspection failed; preserve the session.",
        ));
    }
    serde_json::from_slice(&output.stdout)
        .map_err(|_| AppError::new("Malformed native directory ownership observation."))
}

#[derive(Deserialize)]
#[serde(untagged)]
enum ProcessObservation {
    Absent {
        absent: bool,
    },
    Present {
        pid: u32,
        birth_sec: u64,
        birth_usec: u64,
        zombie: bool,
    },
}

pub(super) fn process_snapshot(pid: u32) -> AppResult<Option<Process>> {
    match query::<ProcessObservation>(&["process", &pid.to_string()])? {
        ProcessObservation::Absent { absent: true } => Ok(None),
        ProcessObservation::Present {
            pid: observed,
            birth_sec,
            birth_usec,
            zombie,
        } if observed == pid && birth_sec > 0 && birth_usec < 1_000_000 => {
            Ok((!zombie).then(|| Process {
                pid,
                birth: format!("{birth_sec}:{birth_usec}"),
            }))
        }
        _ => Err(AppError::new(
            "Native process identity differs; preserve the session.",
        )),
    }
}

#[derive(Clone, Debug, Serialize, Deserialize)]
pub(super) struct MountObservation {
    pub fsid: String,
    pub target: PathBuf,
    source: String,
    filesystem: String,
    readonly: bool,
}

pub(super) fn mount_identity(path: &Path) -> AppResult<Option<String>> {
    let rows: Vec<MountObservation> = query(&["mounts"])?;
    let mut matched = rows.into_iter().filter(|row| row.target == path);
    let Some(row) = matched.next() else {
        return Ok(None);
    };
    if matched.next().is_some()
        || row.fsid.len() != 16
        || !row.fsid.bytes().all(|b| b.is_ascii_hexdigit())
    {
        return Err(AppError::new(
            "Ambiguous native mount identity; preserve the session.",
        ));
    }
    Ok(Some(row.fsid))
}

pub(super) fn caller() -> AppResult<Owner> {
    if crate::effective_uid() != 0 {
        return Err(AppError::new(
            "DragonFly directory mounting requires administrator authorization.",
        ));
    }
    let owner = new_filesystem::invoking_owner()?;
    if owner.uid == 0 {
        return Err(AppError::new(
            "Authorize directory mounting from your nonroot login account.",
        ));
    }
    Ok(owner)
}

pub(super) fn runtime() -> AppResult<PathBuf> {
    // Discovery of ordinary root disk sessions must still work without SUDO_UID.
    Ok(Path::new("/var/run").join(format!(
        "lurker-folders-{}",
        new_filesystem::invoking_owner()?.uid
    )))
}

pub(super) fn validate_command(command: &CommandAction) -> AppResult<()> {
    if matches!(command, CommandAction::Create(c) if c.volume_type == VolumeType::Cryfs) {
        caller()?;
        if command.privilege_mode() != PrivilegeMode::Privileged {
            return Err(AppError::new("DragonFly CryFS creation requires administrator authorization."));
        }
        return Ok(());
    }
    if matches!(command, CommandAction::Create(_)) {
        if crate::effective_uid() == 0 {
            return Err(AppError::new(
                "Create directory vaults as your login user, without sudo.",
            ));
        }
        return Ok(());
    }
    caller()?;
    if command.privilege_mode() != PrivilegeMode::Privileged {
        return Err(AppError::new(
            "DragonFly directory mounts use administrator authorization.",
        ));
    }
    Ok(())
}

pub(super) fn ensure_mountpoint(path: &Path, initializing: bool) -> AppResult<()> {
    let owner = caller()?;
    if initializing {
        if !path.starts_with(runtime()?) {
            return Err(AppError::new("Initialization requires a private runtime mountpoint."));
        }
        let target = directory(path)?;
        private_owned(&target, 0)?;
        // This new empty directory has a root-private ancestor. Give only its
        // held underlay the caller ownership required by the existing adapter.
        new_filesystem::assign_root(&target, owner)?;
        return Ok(());
    }
    if !path.is_absolute() {
        return Err(AppError::new("Use an absolute native mountpoint."));
    }
    match fs::symlink_metadata(path) {
        Ok(m) if m.file_type().is_symlink() => {
            return Err(AppError::new("Mountpoint must not be a symlink."));
        }
        Ok(_) => (),
        Err(e) if e.kind() == std::io::ErrorKind::NotFound => {
            // Directory creation runs under the caller's ordinary permissions.
            // Root never changes ownership or mode of an existing target.
            let mkdir = crate::trusted_privileged_executable(Path::new("/bin/mkdir"))?;
            let mut command = Command::new(mkdir);
            command
                .env_clear()
                .env("PATH", "/bin:/usr/bin")
                .env("LC_ALL", "C")
                .arg("--")
                .arg(path)
                .uid(owner.uid)
                .gid(owner.gid)
                .stdin(Stdio::null());
            // mkdir -m performs an extra mode-setting operation which the
            // qualified fuse-ext2 driver can reject after creating the directory.
            // Create privately under the caller, then verify the actual metadata.
            unsafe {
                command.pre_exec(|| {
                    libc::umask(0o077);
                    Ok(())
                });
            }
            let result = command
                .output()
                .map_err(|e| AppError::io("Create caller mountpoint", e))?;
            if !result.status.success() {
                return Err(AppError::new(
                    "Cannot create a private mountpoint as your login user; choose a writable location or prepare the directory first.",
                ));
            }
        }
        Err(e) => return Err(AppError::io("Inspect native mountpoint", e)),
    }
    let canonical =
        fs::canonicalize(path).map_err(|e| AppError::io("Resolve native mountpoint", e))?;
    private_owned(&directory(&canonical)?, owner.uid)
}

pub(super) fn handles_target(target: &Path, sessions: &[(PathBuf, Session)]) -> AppResult<bool> {
    for (dir, session) in sessions {
        if session.source == target
            || session.mountpoint == target
            || observation(dir, session)?.is_some_and(|row| row.target == target)
        {
            return Ok(true);
        }
    }
    Ok(false)
}

fn boot() -> AppResult<String> {
    let mut stamp = std::mem::MaybeUninit::<libc::timespec>::uninit();
    let mut size = std::mem::size_of::<libc::timespec>();
    let result = unsafe {
        libc::sysctlbyname(
            c"kern.boottime".as_ptr(),
            stamp.as_mut_ptr().cast(),
            &mut size,
            std::ptr::null_mut(),
            0,
        )
    };
    if result != 0 || size != std::mem::size_of::<libc::timespec>() {
        return Err(AppError::new(
            "Cannot confirm the native kernel boot identity.",
        ));
    }
    let stamp = unsafe { stamp.assume_init() };
    if stamp.tv_sec <= 0 || !(0..1_000_000_000).contains(&stamp.tv_nsec) {
        return Err(AppError::new("Invalid native kernel boot identity."));
    }
    Ok(format!("{}:{}", stamp.tv_sec, stamp.tv_nsec))
}

fn directory(path: &Path) -> AppResult<File> {
    if !path.is_absolute() {
        return Err(AppError::new("Absolute native directory required."));
    }
    let mut file = File::open("/").map_err(|e| AppError::io("Open native filesystem root", e))?;
    for component in path.components() {
        match component {
            std::path::Component::RootDir => (),
            std::path::Component::Normal(name) => {
                let name = CString::new(name.as_bytes())
                    .map_err(|_| AppError::new("Invalid native directory component."))?;
                let fd = unsafe {
                    libc::openat(
                        file.as_raw_fd(),
                        name.as_ptr(),
                        libc::O_RDONLY | libc::O_DIRECTORY | libc::O_NOFOLLOW | libc::O_CLOEXEC,
                    )
                };
                if fd < 0 {
                    return Err(AppError::io(
                        "Open held native directory",
                        std::io::Error::last_os_error(),
                    ));
                }
                file = unsafe { File::from_raw_fd(fd) };
            }
            _ => return Err(AppError::new("Normalized native directory required.")),
        }
    }
    Ok(file)
}

fn held_identity(file: &File) -> AppResult<Identity> {
    let m = file
        .metadata()
        .map_err(|e| AppError::io("Inspect held native directory", e))?;
    Ok(Identity {
        device: m.dev(),
        inode: m.ino(),
    })
}

fn private_owned(file: &File, uid: u32) -> AppResult<()> {
    let m = file
        .metadata()
        .map_err(|e| AppError::io("Inspect native directory ownership", e))?;
    if !m.is_dir() || m.uid() != uid || m.mode() & 0o077 != 0 {
        return Err(AppError::new(
            "Use private directories owned by your invoking account.",
        ));
    }
    Ok(())
}

#[derive(Clone, Debug, Serialize, Deserialize)]
pub(super) struct Binding {
    uid: u32,
    boot: String,
    parent: Identity,
    underlay: Identity,
    leaf: PathBuf,
    #[serde(default)]
    pub(super) initializing: bool,
}

pub(super) fn binding(source: &Path, target: &Path, initializing: bool) -> AppResult<Binding> {
    let owner = caller()?;
    if target.as_os_str().as_bytes().len() >= 80 {
        return Err(AppError::new(
            "DragonFly native mount paths must be shorter than 80 bytes.",
        ));
    }
    if initializing && (!source.starts_with(runtime()?) || !target.starts_with(runtime()?)) {
        return Err(AppError::new("Initialization must remain in the protected runtime."));
    }
    private_owned(&directory(source)?, if initializing { 0 } else { owner.uid })?;
    let held = directory(target)?;
    private_owned(&held, owner.uid)?;
    let parent = directory(
        target
            .parent()
            .ok_or_else(|| AppError::new("Native mount parent missing."))?,
    )?;
    Ok(Binding {
        initializing,
        uid: owner.uid,
        boot: boot()?,
        parent: held_identity(&parent)?,
        underlay: held_identity(&held)?,
        leaf: target
            .file_name()
            .ok_or_else(|| AppError::new("Native mount leaf missing."))?
            .into(),
    })
}

pub(super) fn validate_backend(path: &Path) -> AppResult<PathBuf> {
    caller()?;
    let executable = crate::trusted_privileged_executable(path)?;
    let version = native_command()?
        .arg("--version")
        .output()
        .map_err(|e| AppError::io("Inspect native mount tool version", e))?;
    if !version.status.success() || version.stdout != b"lurker DragonFly native folder adapter 4\n"
    {
        return Err(AppError::new(
            "Install the current administrator-owned DragonFly directory backend and native mount tool.",
        ));
    }
    Ok(executable)
}

pub(super) fn configure_supervisor(command: &mut Command, executable: &Path) -> AppResult<()> {
    let owner = caller()?;
    let executable = validate_backend(executable)?;
    command
        .env_clear()
        .env("PATH", "/sbin:/bin:/usr/sbin:/usr/bin:/usr/local/bin")
        .env("LC_ALL", "C")
        .env("HOME", "/")
        .env("SUDO_UID", owner.uid.to_string())
        .env(
            "LURKER_BACKEND_DIR",
            executable
                .parent()
                .ok_or_else(|| AppError::new("Native backend directory missing."))?,
        );
    Ok(())
}

pub(super) struct Held {
    _source: File,
    target: File,
    _parent: File,
    fuse: Option<File>,
    pub mounted_possible: bool,
}

pub(super) fn prepare(
    dir: &Path,
    session: &Session,
    command: &mut Command,
    args: &mut Vec<OsString>,
) -> AppResult<Held> {
    let owner = caller()?;
    let binding = session
        .dragonfly
        .as_ref()
        .ok_or_else(|| AppError::new("Native directory ownership binding missing."))?;
    if !matches!(session.backend, VolumeType::Gocryptfs | VolumeType::Cryfs | VolumeType::Cryptomator)
        || session.readonly
        || binding.uid != owner.uid
        || binding.boot != boot()?
    {
        return Err(AppError::new(
            "Native directory session does not match this caller, backend and boot.",
        ));
    }
    let source = directory(&session.source)?;
    let target = directory(&session.mountpoint)?;
    let parent = directory(
        session
            .mountpoint
            .parent()
            .ok_or_else(|| AppError::new("Native mount parent missing."))?,
    )?;
    private_owned(&source, if binding.initializing { 0 } else { owner.uid })?;
    private_owned(&target, owner.uid)?;
    if held_identity(&source)? != session.source_identity
        || held_identity(&target)? != binding.underlay
        || held_identity(&parent)? != binding.parent
    {
        return Err(AppError::new(
            "Native source or target changed before startup; preserve the session.",
        ));
    }
    // As with the native disk filesystem adapter, load the stock prerequisite
    // on demand. A guest reboot may leave FUSE unloaded and /dev/fuse absent.
    if !Path::new("/dev/fuse").exists() {
        let loader = crate::trusted_privileged_executable(Path::new("/sbin/kldload"))?;
        let loaded = Command::new(loader)
            .env_clear()
            .env("PATH", "/sbin:/bin:/usr/sbin:/usr/bin")
            .env("LC_ALL", "C")
            .arg("fuse")
            .stdin(Stdio::null())
            .output()
            .map_err(|e| AppError::io("Load native FUSE prerequisite", e))?;
        if !loaded.status.success() {
            return Err(AppError::new("Cannot load the native FUSE prerequisite."));
        }
    }
    let fuse = OpenOptions::new()
        .read(true)
        .write(true)
        .custom_flags(libc::O_NOFOLLOW | libc::O_CLOEXEC)
        .open("/dev/fuse")
        .map_err(|e| AppError::io("Open native FUSE descriptor", e))?;
    let sourcefd = source.as_raw_fd();
    let fusefd = fuse.as_raw_fd();
    command
        .env_clear()
        .env("PATH", "/sbin:/bin:/usr/sbin:/usr/bin:/usr/local/bin")
        .env("HOME", "/")
        .env("LC_ALL", "C")
        .env("NO_COLOR", "1");
    if session.backend == VolumeType::Cryfs {
        // Reuse the stock libfuse descriptor interface already used by the
        // native filesystem adapter. The existing helper mounts the held
        // target; CryFS only validates this private, unmounted probe directory.
        let probe = dir.join("engine-mountpoint");
        secure_dir(&probe)?;
        let state_root = Path::new("/var/db/lurker-cryfs");
        secure_dir(state_root)?;
        let state = state_root.join(owner.uid.to_string());
        secure_dir(&state)?;
        *args = mount_args(VolumeType::Cryfs, Path::new("."), &probe, false)?;
        if binding.initializing {
            args.splice(0..0, ["--cipher", "aes-256-gcm", "--blocksize", "16384"].map(OsString::from));
        }
        args.splice(0..0, [
            OsString::from("-o"), format!("uid={}", owner.uid).into(),
            OsString::from("-o"), format!("gid={}", owner.gid).into(),
        ]);
        command
            .env("FUSE_DEV_FD", fusefd.to_string())
            .env("FUSE_NO_MOUNT", "1")
            .env("CRYFS_FRONTEND", "noninteractive")
            .env("CRYFS_NO_UPDATE_CHECK", "true")
            .env("CRYFS_LOCAL_STATE_DIR", state)
            .uid(0)
            .gid(0);
    } else if session.backend == VolumeType::Cryptomator {
        *args = mount_args(VolumeType::Cryptomator, Path::new("."), &session.mountpoint, false)?;
        command
            .env("FUSE_DEV_FD", fusefd.to_string())
            .env("FUSE_NO_MOUNT", "1")
            .uid(owner.uid)
            .gid(owner.gid);
    } else {
        *args = ["-fg", "-q", "-noprealloc", "-passfile", "/dev/stdin", "."]
            .map(OsString::from)
            .into();
        args.push(format!("/dev/fd/{fusefd}").into());
        command.uid(owner.uid).gid(owner.gid);
    }
    unsafe {
        command.pre_exec(move || {
            if libc::fchdir(sourcefd) != 0 {
                return Err(std::io::Error::last_os_error());
            }
            let flags = libc::fcntl(fusefd, libc::F_GETFD);
            if flags < 0 || libc::fcntl(fusefd, libc::F_SETFD, flags & !libc::FD_CLOEXEC) < 0 {
                return Err(std::io::Error::last_os_error());
            }
            Ok(())
        });
    }
    Ok(Held {
        _source: source,
        target,
        _parent: parent,
        fuse: Some(fuse),
        mounted_possible: false,
    })
}

#[derive(Serialize, Deserialize)]
pub(super) struct AttachResult {
    code: Option<i32>,
    mounted: Option<MountObservation>,
}

pub(super) fn attach(
    dir: &Path,
    session: &Session,
    worker: &Child,
    held: &mut Held,
) -> AppResult<()> {
    let owner = caller()?;
    let identity: serde_json::Value = query(&["process", &worker.id().to_string()])?;
    let worker_uid = if session.backend == VolumeType::Cryfs { 0 } else { owner.uid };
    if ["uid", "ruid", "svuid"]
        .iter()
        .any(|key| identity[*key].as_u64() != Some(worker_uid as u64))
        || identity["zombie"] != false
    {
        return Err(AppError::new(
            "Native engine does not have its required execution identity.",
        ));
    }
    supervisor::write_record(dir, "native-attach-attempt.json", &true)?;
    // Reuse the protected device-label pattern of the qualified disk adapter.
    // Kernel FSIDs may be reused; this source name belongs to this session.
    let alias = dir.join("fuse");
    if alias.as_os_str().as_bytes().len() >= 80 {
        return Err(AppError::new(
            "Native FUSE source path exceeds the host limit.",
        ));
    }
    std::os::unix::fs::symlink("/dev/fuse", &alias)
        .map_err(|e| AppError::io("Reserve native FUSE session source", e))?;
    let fusefd = held
        .fuse
        .as_ref()
        .ok_or_else(|| AppError::new("Native FUSE descriptor missing."))?
        .as_raw_fd();
    let targetfd = held.target.as_raw_fd();
    let mut command = native_command()?;
    command
        .args([
            "mount",
            &fusefd.to_string(),
            &targetfd.to_string(),
            &owner.uid.to_string(),
        ])
        .arg(&alias)
        .stdout(Stdio::piped())
        .stderr(Stdio::piped());
    unsafe {
        command.pre_exec(move || {
            for fd in [fusefd, targetfd] {
                let flags = libc::fcntl(fd, libc::F_GETFD);
                if flags < 0 || libc::fcntl(fd, libc::F_SETFD, flags & !libc::FD_CLOEXEC) < 0 {
                    return Err(std::io::Error::last_os_error());
                }
            }
            Ok(())
        });
    }
    let child = match command.spawn() {
        Ok(child) => child,
        Err(error) => {
            supervisor::write_record(
                dir,
                "native-attach-result.json",
                &AttachResult {
                    code: Some(1),
                    mounted: None,
                },
            )?;
            return Err(AppError::io("Start native FUSE mount", error));
        }
    };
    held.mounted_possible = true;
    let recorded = process_snapshot(child.id()).and_then(|process| {
        process
            .map(|process| supervisor::write_record(dir, "native-attach-process.json", &process))
            .transpose()
    });
    let output = child
        .wait_with_output()
        .map_err(|e| AppError::io("Wait for native FUSE mount", e))?;
    held.fuse.take();
    held.mounted_possible = !matches!(output.status.code(), Some(1 | 2 | 64 | 77));
    let mut result = AttachResult {
        code: output.status.code(),
        mounted: None,
    };
    if output.status.success() {
        let row: MountObservation = serde_json::from_slice(&output.stdout).map_err(|_| {
            AppError::new("Native mount identity response is malformed; session retained.")
        })?;
        let binding = session
            .dragonfly
            .as_ref()
            .ok_or_else(|| AppError::new("Native directory binding missing."))?;
        if Path::new(&row.source) != alias
            || row.filesystem != "fuse"
            || row.readonly
            || row.target.file_name() != Some(binding.leaf.as_os_str())
            || held_identity(&directory(
                row.target
                    .parent()
                    .ok_or_else(|| AppError::new("Native mounted parent missing."))?,
            )?)? != binding.parent
        {
            return Err(AppError::new(
                "Native mounted directory ownership differs; session retained.",
            ));
        }
        result.mounted = Some(row);
    }
    supervisor::write_record(dir, "native-attach-result.json", &result)?;
    recorded?;
    if result.code != Some(0) || result.mounted.is_none() {
        return Err(AppError::new(
            "Native FUSE mounting failed; inspect the retained session.",
        ));
    }
    Ok(())
}

pub(super) fn abort_unmounted_start(child: &mut Child) -> AppResult<std::process::ExitStatus> {
    // Called only before native mounting, or after its explicit failure result.
    // The monitor still owns Child, so this PID cannot be reused before wait.
    if child
        .try_wait()
        .map_err(|e| AppError::io("Inspect owned startup child", e))?
        .is_none()
    {
        if unsafe { libc::kill(child.id() as i32, libc::SIGTERM) } != 0
            && std::io::Error::last_os_error().raw_os_error() != Some(libc::ESRCH)
        {
            return Err(AppError::io(
                "Stop failed unmounted startup",
                std::io::Error::last_os_error(),
            ));
        }
    }
    child
        .wait()
        .map_err(|e| AppError::io("Wait for failed unmounted startup", e))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn cached_native_mount_query_observes_root_and_absent_fixture() {
        assert!(mount_identity(Path::new("/")).unwrap().is_some());
        let unmounted = std::env::temp_dir().join(format!("lurker-mount-query-{}", nonce()));
        assert!(mount_identity(&unmounted).unwrap().is_none());
    }

    #[test]
    fn native_boot_identity_is_stable() {
        let first = boot().unwrap();
        assert_eq!(first, boot().unwrap());
        assert!(first.split_once(':').is_some());
    }

    #[test]
    fn held_directory_rejects_a_replaced_symlink_component() {
        let root = std::env::temp_dir().join(format!("lurker-held-directory-{}", nonce()));
        secure_dir(&root).unwrap();
        let source = root.join("source");
        let moved = root.join("moved");
        fs::create_dir(&source).unwrap();
        let held = directory(&source).unwrap();
        let identity = held_identity(&held).unwrap();
        fs::rename(&source, &moved).unwrap();
        std::os::unix::fs::symlink(&moved, &source).unwrap();
        assert!(directory(&source).is_err());
        assert_eq!(identity, held_identity(&held).unwrap());
        assert_eq!(identity, Identity::read(&moved).unwrap());
        drop(held);
        fs::remove_dir_all(root).unwrap();
    }
}
