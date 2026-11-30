//! Short caller-only file operations and upstream non-mounting initializers.
use super::*;
use crate::new_filesystem::Owner;
use std::ffi::CStr;

pub(super) fn home(owner: Owner) -> AppResult<PathBuf> {
    let mut buffer = vec![0u8; 65536];
    let mut entry = std::mem::MaybeUninit::<libc::passwd>::uninit();
    let mut result = std::ptr::null_mut();
    if unsafe { libc::getpwuid_r(owner.uid, entry.as_mut_ptr(), buffer.as_mut_ptr().cast(), buffer.len(), &mut result) } != 0
        || result.is_null() { return Err(AppError::new("Cannot resolve invoking user's home directory.")); }
    let entry = unsafe { entry.assume_init() };
    if entry.pw_dir.is_null() || entry.pw_uid != owner.uid || entry.pw_gid != owner.gid {
        return Err(AppError::new("Invoking account identity changed."));
    }
    use std::os::unix::ffi::OsStrExt;
    let path = PathBuf::from(std::ffi::OsStr::from_bytes(unsafe { CStr::from_ptr(entry.pw_dir) }.to_bytes()));
    if !path.is_absolute() { return Err(AppError::new("Invoking account has no absolute home directory.")); }
    Ok(path)
}

/// These processes never acquire a plaintext mount. Timeout teardown is only
/// for this invocation's owned short child, never a journaled engine/worker.
fn execute(mut command: Command, owner: Owner, descriptors: &[&File], secret: Option<&str>) -> AppResult<Vec<u8>> {
    if crate::effective_uid() != 0 || owner.uid == 0 { return Err(AppError::new("Native caller operation requires an authorized login account.")); }
    let home = home(owner)?;
    let output = tempfile::tempfile().map_err(|e| AppError::io("Open caller operation receipt", e))?;
    command.env_clear().env("PATH", "/usr/bin:/bin").env("HOME", home)
        .env("NO_COLOR", "1").stdin(if secret.is_some() { Stdio::piped() } else { Stdio::null() })
        .stdout(Stdio::from(output.try_clone().map_err(|e| AppError::io("Hold caller receipt", e))?))
        .stderr(Stdio::null());
    let descriptors: Vec<_> = descriptors.iter().map(|file| file.as_raw_fd()).collect();
    unsafe {
        command.pre_exec(move || {
            if libc::setgroups(1, &owner.gid) != 0 || libc::setresgid(owner.gid, owner.gid, owner.gid) != 0
                || libc::setresuid(owner.uid, owner.uid, owner.uid) != 0
                || libc::getuid() != owner.uid || libc::geteuid() != owner.uid
                || libc::getgid() != owner.gid || libc::getegid() != owner.gid
                || libc::setuid(0) != -1 || std::io::Error::last_os_error().raw_os_error() != Some(libc::EPERM) {
                return Err(std::io::Error::from_raw_os_error(libc::EPERM));
            }
            libc::umask(0o077);
            for fd in &descriptors {
                if libc::fcntl(*fd, libc::F_SETFD, 0) < 0 { return Err(std::io::Error::last_os_error()); }
            }
            Ok(())
        });
    }
    let mut child = command.spawn().map_err(|e| AppError::io("Start invoking-user file operation", e))?;
    let supplied = secret.map(|secret| send(&mut child, secret)).transpose();
    let started = Instant::now();
    let status = loop {
        match child.try_wait().map_err(|e| AppError::io("Observe caller file operation", e))? {
            Some(status) => break status,
            None if started.elapsed() < Duration::from_secs(180) => std::thread::sleep(Duration::from_millis(25)),
            None => {
                child.kill().map_err(|e| AppError::io("Stop owned non-mounting initializer", e))?;
                child.wait().map_err(|e| AppError::io("Reap owned initializer", e))?;
                return Err(AppError::new("Caller file operation timed out; initialization retained."));
            }
        }
    };
    supplied?;
    if !status.success() { return Err(AppError::new("Caller file operation failed; initialization retained.")); }
    if output.metadata().map_err(|e| AppError::io("Inspect caller receipt", e))?.len() > 65536 {
        return Err(AppError::new("Caller receipt exceeds its bound."));
    }
    use std::io::{Seek, SeekFrom};
    let mut output = output;
    output.seek(SeekFrom::Start(0)).map_err(|e| AppError::io("Read caller receipt", e))?;
    let mut bytes = Vec::new();
    output.take(65537).read_to_end(&mut bytes).map_err(|e| AppError::io("Read caller receipt", e))?;
    if bytes.len() > 65536 { return Err(AppError::new("Caller receipt exceeds its bound.")); }
    Ok(bytes)
}

pub(super) fn files(owner: Owner, arguments: &[OsString], descriptors: &[&File]) -> AppResult<Vec<u8>> {
    let executable = crate::trusted_privileged_executable(&std::env::current_exe().map_err(|e| AppError::io("Locate installed file helper", e))?)?;
    let mut command = Command::new(executable);
    command.arg("--lurker-dragonfly-folder-files").args(arguments);
    execute(command, owner, descriptors, None)
}

pub(super) fn local_state(owner: Owner, kind: VolumeType) -> AppResult<PathBuf> {
    let path = home(owner)?.join(".local/state/lurker/dragonfly").join(kind.as_str());
    let bytes = files(owner, &["state".into(), path.into_os_string()], &[])?;
    serde_json::from_slice(&bytes).map_err(|_| AppError::new("Invalid caller-local state receipt."))
}

pub(super) fn initialize(owner: Owner, kind: VolumeType, executable: &Path, target: &Path, secret: &str) -> AppResult<()> {
    let mut command = Command::new(executable);
    match kind {
        VolumeType::Gocryptfs => { command.args(["-q", "-init", "-scryptn", "16", "-passfile", "/dev/stdin"]); }
        VolumeType::Cryptomator => { command.arg("init"); }
        _ => return Err(AppError::new("This backend requires the native managed broker for initialization.")),
    }
    command.arg(target);
    execute(command, owner, &[], Some(secret))?;
    Ok(())
}
