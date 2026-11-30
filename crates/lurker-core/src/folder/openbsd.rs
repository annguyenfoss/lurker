//! OpenBSD base FUSE requires root. Keep elevation confined to CryFS and to
//! already-open vault, mountpoint and state directories using native unveil.
use super::*;
use crate::new_filesystem::{self, Owner};
use std::ffi::{CStr, CString};
use std::os::fd::FromRawFd;
use std::os::unix::ffi::OsStrExt;
mod runtime;
use super::publication::{cpath, fd_error, open_at, directory, identity,
    publication_parent, publish, PublishRequest};

pub(super) fn validate_backend(path: &Path) -> AppResult<PathBuf> {
    runtime::validate(path)
}

pub(super) fn validate_command(command: &CommandAction) -> AppResult<()> {
    caller()?;
    if command.privilege_mode() != PrivilegeMode::Privileged {
        return Err(AppError::new(
            "OpenBSD CryFS uses the authorized native FUSE route.",
        ));
    }
    match command {
        CommandAction::Create(c) if c.volume_type == VolumeType::Cryfs => Ok(()),
        CommandAction::Mount(c)
            if c.volume_type == VolumeType::Cryfs
                || (c.volume_type == VolumeType::Auto
                    && detect_type(&c.source)? == VolumeType::Cryfs) =>
        {
            Ok(())
        }
        CommandAction::Unmount(c)
            if matches!(c.volume_type, VolumeType::Cryfs | VolumeType::Auto) =>
        {
            Ok(())
        }
        _ => Err(AppError::new(
            "Only OpenBSD CryFS uses privileged directory encryption.",
        )),
    }
}

pub(super) fn caller() -> AppResult<Owner> {
    if crate::effective_uid() != 0 {
        return Err(AppError::new(
            "OpenBSD CryFS needs administrator authorization for native FUSE.",
        ));
    }
    new_filesystem::invoking_owner()
}

pub(super) fn runtime() -> AppResult<PathBuf> {
    Ok(Path::new("/var/run").join(format!("lurker-folders-{}", caller()?.uid)))
}

fn owned_directory(file: &File, path: &Path, owner: Owner) -> AppResult<()> {
    let m = file
        .metadata()
        .map_err(|e| AppError::io("Inspect directory owner", e))?;
    let private_initialization = m.uid() == 0 && path.starts_with(runtime()?);
    if !m.is_dir() || (m.uid() != owner.uid && !private_initialization) || m.mode() & 0o022 != 0 {
        return Err(AppError::new(
            "CryFS directories must be private and owned by you or the administrator.",
        ));
    }
    Ok(())
}

pub(super) fn create(runtime: &Runtime, command: CreateCommand, output: Output) -> AppResult<()> {
    super::publication::create(runtime, command, output, caller()?)
}

pub(super) fn held_mountpoint(path: &Path) -> AppResult<Identity> {
    let file = directory(path)?;
    owned_directory(&file, path, caller()?)?;
    identity(&file)
}

pub(super) fn ensure_mountpoint(path: &Path) -> AppResult<()> {
    let owner = caller()?;
    if path.starts_with(runtime()?) {
        secure_dir(path)?;
        return Ok(());
    }
    let (_, parent, name) = publication_parent(path, owner)?;
    let expected = publish(parent, &name, owner, PublishRequest { tree: None })?;
    if held_mountpoint(path)? != expected {
        return Err(AppError::new(
            "Mountpoint parent changed; preserve existing storage.",
        ));
    }
    Ok(())
}

pub(super) fn initialize_owner(session: &Session) -> AppResult<()> {
    let root = directory(&session.mountpoint)?;
    if Some(identity(&root)?) != session.mounted_directory
        || mount_identity(&session.mountpoint)? != session.mount_identity
    {
        return Err(AppError::new(
            "New plaintext filesystem changed before ownership initialization.",
        ));
    }
    new_filesystem::assign_root(&root, caller()?)
}

fn unveil(path: &CStr, permissions: &CStr) -> std::io::Result<()> {
    if unsafe { libc::unveil(path.as_ptr(), permissions.as_ptr()) } == 0 {
        Ok(())
    } else {
        Err(std::io::Error::last_os_error())
    }
}

pub(super) fn configure_supervisor(command: &mut Command, executable: &Path) -> AppResult<()> {
    let owner = caller()?;
    let executable = validate_backend(executable)?;
    command
        .env_clear()
        .env("PATH", "/sbin:/bin:/usr/sbin:/usr/bin:/usr/local/bin")
        .env("LC_ALL", "C")
        .env("HOME", runtime()?)
        .env("SUDO_UID", owner.uid.to_string())
        .env(
            "LURKER_BACKEND_DIR",
            executable
                .parent()
                .ok_or_else(|| AppError::new("Missing trusted backend directory."))?,
        );
    Ok(())
}

fn engine_state(owner: Owner, initializing: bool) -> AppResult<PathBuf> {
    if initializing {
        let path = runtime()?.join("initial-state");
        secure_dir(&path)?;
        return Ok(path);
    }
    let parent = Path::new("/var/db/lurker-cryfs-state");
    match fs::DirBuilder::new().mode(0o755).create(parent) {
        Ok(()) => (),
        Err(e) if e.kind() == std::io::ErrorKind::AlreadyExists => (),
        Err(e) => return Err(AppError::io("Create native CryFS state parent", e)),
    }
    crate::trust::trusted_runtime_directory(parent)?;
    let parent_fd = directory(parent)?;
    let name = CString::new(owner.uid.to_string()).unwrap();
    let made = unsafe { libc::mkdirat(parent_fd.as_raw_fd(), name.as_ptr(), 0o700) } == 0;
    if !made && std::io::Error::last_os_error().raw_os_error() != Some(libc::EEXIST) { return Err(fd_error("Create caller CryFS state")); }
    let held = open_at(&parent_fd, &name, libc::O_RDONLY | libc::O_DIRECTORY, 0)?;
    if made { new_filesystem::assign_root(&held, owner)?; }
    let metadata = held.metadata().map_err(|e| AppError::io("Inspect caller CryFS state", e))?;
    if metadata.uid() != owner.uid || metadata.gid() != owner.gid || metadata.mode() & 0o077 != 0 { return Err(AppError::new("Existing CryFS state must remain private and owned by its caller.")); }
    Ok(parent.join(owner.uid.to_string()))
}

/// Pass validated held directories to the native engine. It applies and locks
/// unveil inside main, after exec has reset any inherited unveil policy.
pub(super) fn confine(
    command: &mut Command,
    _executable: &Path,
    session: &Session,
    initializing: bool,
) -> AppResult<()> {
    let source = directory(&session.source)?;
    let mountpoint = directory(&session.mountpoint)?;
    let owner = caller()?;
    owned_directory(&source, &session.source, owner)?;
    owned_directory(&mountpoint, &session.mountpoint, owner)?;
    if identity(&source)? != session.source_identity
        || Some(identity(&mountpoint)?) != session.openbsd_underlay
    {
        return Err(AppError::new(
            "Vault or empty mountpoint changed before confined launch.",
        ));
    }
    let engine_owner = if initializing { Owner { uid: 0, gid: 0 } } else { owner };
    let state_path = engine_state(engine_owner, initializing)?;
    let state = directory(&state_path)?;
    command
        .env_clear()
        .env("PATH", "/sbin:/bin:/usr/sbin:/usr/bin:/usr/local/bin")
        .env("LC_ALL", "C")
        .env("HOME", runtime()?)
        .env("CRYFS_FRONTEND", "noninteractive")
        .env("CRYFS_NO_UPDATE_CHECK", "1")
        .env("CRYFS_LOCAL_STATE_DIR", state_path)
        .env("LURKER_CRYFS_UNVEIL_PROTOCOL", "1")
        .env("LURKER_CRYFS_CALLER_UID", engine_owner.uid.to_string())
        .env("LURKER_CRYFS_CALLER_GID", engine_owner.gid.to_string())
        .env("LURKER_CRYFS_SOURCE_FD", source.as_raw_fd().to_string())
        .env("LURKER_CRYFS_MOUNT_FD", mountpoint.as_raw_fd().to_string())
        .env("LURKER_CRYFS_STATE_FD", state.as_raw_fd().to_string());
    unsafe {
        command.pre_exec(move || {
            for directory in [&source, &mountpoint, &state] {
                if libc::fcntl(directory.as_raw_fd(), libc::F_SETFD, 0) < 0 {
                    return Err(std::io::Error::last_os_error());
                }
            }
            Ok(())
        });
    }
    Ok(())
}

/// Resolve relative to a held parent, so a renamed ancestor cannot redirect
/// teardown. A mounted leaf cannot be renamed by an unprivileged caller.
pub(super) fn unmount(path: &Path, expected: &str) -> AppResult<std::process::Output> {
    let value: serde_json::Value = serde_json::from_str(
        expected
            .strip_prefix("openbsd-fsid:")
            .ok_or_else(|| AppError::new("Missing native folder mount identity."))?,
    )
    .map_err(|_| AppError::new("Invalid native folder mount identity."))?;
    let fsid: Vec<u8> = value["fsid"]
        .as_array()
        .ok_or_else(|| AppError::new("Missing native fsid."))?
        .iter()
        .map(|n| {
            n.as_u64()
                .and_then(|n| u8::try_from(n).ok())
                .ok_or_else(|| AppError::new("Invalid native fsid."))
        })
        .collect::<AppResult<_>>()?;
    if fsid.len() != std::mem::size_of::<libc::fsid_t>() {
        return Err(AppError::new("Unexpected native fsid size."));
    }
    let parent = directory(
        path.parent()
            .ok_or_else(|| AppError::new("Invalid mountpoint parent."))?,
    )?;
    let name = cpath(Path::new(
        path.file_name()
            .ok_or_else(|| AppError::new("Invalid mountpoint name."))?,
    ))?;
    let executable = crate::trusted_system_executable("true")?;
    let mut command = Command::new(executable);
    command
        .env_clear()
        .stdin(Stdio::null())
        .stdout(Stdio::null())
        .stderr(Stdio::piped());
    unsafe {
        command.pre_exec(move || {
            if libc::fchdir(parent.as_raw_fd()) != 0 {
                return Err(std::io::Error::last_os_error());
            }
            let fd = libc::open(
                name.as_ptr(),
                libc::O_RDONLY | libc::O_DIRECTORY | libc::O_NOFOLLOW | libc::O_CLOEXEC,
            );
            if fd < 0 {
                return Err(std::io::Error::last_os_error());
            }
            let mut info = std::mem::MaybeUninit::<libc::statfs>::uninit();
            let queried = libc::fstatfs(fd, info.as_mut_ptr());
            let error = std::io::Error::last_os_error();
            libc::close(fd);
            if queried != 0 {
                return Err(error);
            }
            let pointer = std::ptr::addr_of!((*info.as_ptr()).f_fsid);
            let observed = std::slice::from_raw_parts(
                pointer.cast::<u8>(),
                std::mem::size_of::<libc::fsid_t>(),
            );
            if observed != fsid {
                return Err(std::io::Error::other(
                    "Native folder fsid changed; preserve its mount.",
                ));
            }
            if libc::unmount(name.as_ptr(), 0) != 0 {
                return Err(std::io::Error::last_os_error());
            }
            Ok(())
        });
    }
    command.output().map_err(|e| {
        AppError::io(
            "Normal anchored native folder unmount failed; session preserved",
            e,
        )
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::folder::publication::{CipherTree, publish_entries};
    #[test]
    fn publication_descriptors_confine_renamed_parents_and_reject_links() {
        let root = tempfile::tempdir().unwrap();
        let original = root.path().join("original");
        let moved = root.path().join("moved");
        let outside = root.path().join("outside");
        fs::create_dir(&original).unwrap();
        fs::create_dir(&outside).unwrap();
        let held = directory(&original).unwrap();
        fs::rename(&original, &moved).unwrap();
        std::os::unix::fs::symlink(&outside, &original).unwrap();
        let tree = CipherTree::Directory(vec![(
            "ciphertext".into(),
            CipherTree::File(b"new ciphertext".to_vec()),
        )]);
        publish_entries(&tree, &held).unwrap();
        assert_eq!(
            fs::read(moved.join("ciphertext")).unwrap(),
            b"new ciphertext"
        );
        assert!(!outside.join("ciphertext").exists());
        assert!(directory(&original).is_err());
        let target = moved.join("alias");
        fs::write(outside.join("preserve"), b"preserve").unwrap();
        std::os::unix::fs::symlink(outside.join("preserve"), &target).unwrap();
        let tree = CipherTree::Directory(vec![(
            "alias".into(),
            CipherTree::File(b"replace".to_vec()),
        )]);
        assert!(publish_entries(&tree, &held).is_err());
        assert_eq!(fs::read(outside.join("preserve")).unwrap(), b"preserve");
    }

    #[test]
    fn unveil_remembers_directory_identity_across_path_replacement() {
        const CHILD: &str = "LURKER_TEST_OPENBSD_UNVEIL_FD";
        if let Ok(fd) = std::env::var(CHILD) {
            let fd: i32 = fd.parse().unwrap();
            let target = std::env::var_os("LURKER_TEST_OPENBSD_UNVEIL_TARGET").unwrap();
            assert_eq!(unsafe { libc::fchdir(fd) }, 0);
            unveil(c".", c"rwc").unwrap();
            assert_eq!(
                unsafe { libc::unveil(std::ptr::null(), std::ptr::null()) },
                0
            );
            assert!(fs::write(target, b"must not write").is_err());
            return;
        }
        let root = tempfile::tempdir().unwrap();
        let original = root.path().join("original");
        let moved = root.path().join("moved");
        fs::create_dir(&original).unwrap();
        let held = directory(&original).unwrap();
        fs::rename(&original, &moved).unwrap();
        fs::create_dir(&original).unwrap();
        let target = original.join("must-not-write");
        let mut command = Command::new(std::env::current_exe().unwrap());
        command.args(["--exact", "folder::openbsd::tests::unveil_remembers_directory_identity_across_path_replacement"])
            .env_clear().env(CHILD, held.as_raw_fd().to_string()).env("LURKER_TEST_OPENBSD_UNVEIL_TARGET", &target)
            .stdout(Stdio::null()).stderr(Stdio::null());
        unsafe {
            command.pre_exec(move || {
                if libc::fcntl(held.as_raw_fd(), libc::F_SETFD, 0) < 0 {
                    return Err(std::io::Error::last_os_error());
                }
                Ok(())
            });
        }
        assert!(command.status().unwrap().success());
        assert!(!target.exists());
    }
}
