//! Persisted ownership of the external native FreeBSD guardian. Files discover
//! a live service; only its authenticated RPC can authorize outer detach.
use super::super::{args, exec, private_owned, sync_directory, Identity, Registry, Session};
use crate::{AppError, AppResult};
use serde::{Deserialize, Serialize};
use std::fs::{self, OpenOptions};
use std::io::Read;
use std::os::unix::fs::{DirBuilderExt, FileTypeExt, MetadataExt, OpenOptionsExt};
use std::path::{Path, PathBuf};
use std::process::{Child, Command, Stdio};
use std::time::{Duration, Instant};

const COMPONENT: &str = "/usr/local/sbin/lklfuse-host-guardian";
const MARKER: &str = "freebsd-lkl-guardian-5";
const FRAME: usize = 512;
pub(in crate::bsd) const INITIALIZATION_PARENT: &str = "/var/run/lurker-init";

pub(in crate::bsd) fn initialization_target(session_id: &str) -> AppResult<PathBuf> {
    if session_id.is_empty()
        || session_id.len() > 128
        || !session_id
            .bytes()
            .all(|b| b.is_ascii_alphanumeric() || b == b'-')
    {
        return Err(retained());
    }
    let parent = Path::new(INITIALIZATION_PARENT);
    match fs::DirBuilder::new().mode(0o711).create(parent) {
        Ok(()) => sync_directory(parent.parent().ok_or_else(retained)?)?,
        Err(e) if e.kind() == std::io::ErrorKind::AlreadyExists => (),
        Err(e) => return Err(AppError::io("Create native initialization parent", e)),
    }
    crate::trust::trusted_runtime_directory(parent)?;
    if fs::symlink_metadata(parent)
        .map_err(|e| AppError::io("Inspect initialization parent", e))?
        .mode()
        & 0o7777
        != 0o711
    {
        return Err(retained());
    }
    Ok(parent.join(format!("init-{session_id}")))
}

pub(in crate::bsd) fn filesystem_type(mapped: &str) -> AppResult<Option<&'static str>> {
    super::filesystems::guardian_type(mapped)
}

#[derive(Clone, Debug, Serialize, Deserialize, PartialEq)]
struct Process {
    pid: u32,
    birth_sec: u64,
    birth_usec: u64,
    boot_sec: u64,
    boot_usec: u64,
    real_uid: u32,
    effective_uid: u32,
}

impl Process {
    fn capture(pid: u32) -> AppResult<Self> {
        if pid == 0 || pid > i32::MAX as u32 {
            return Err(retained());
        }
        let mut mib = [
            libc::CTL_KERN,
            libc::KERN_PROC,
            libc::KERN_PROC_PID,
            pid as i32,
        ];
        let mut native = std::mem::MaybeUninit::<libc::kinfo_proc>::zeroed();
        let mut length = std::mem::size_of::<libc::kinfo_proc>();
        let mut boot = std::mem::MaybeUninit::<libc::timeval>::zeroed();
        let mut boot_length = std::mem::size_of::<libc::timeval>();
        // SAFETY: sysctl receives exact writable native structures and their
        // lengths. Both returned sizes are checked before reading any field.
        if unsafe {
            libc::sysctl(
                mib.as_mut_ptr(),
                4,
                native.as_mut_ptr().cast(),
                &mut length,
                std::ptr::null_mut(),
                0,
            )
        } != 0
            || length != std::mem::size_of::<libc::kinfo_proc>()
            || unsafe {
                libc::sysctlbyname(
                    c"kern.boottime".as_ptr(),
                    boot.as_mut_ptr().cast(),
                    &mut boot_length,
                    std::ptr::null_mut(),
                    0,
                )
            } != 0
            || boot_length != std::mem::size_of::<libc::timeval>()
        {
            return Err(retained());
        }
        let native = unsafe { native.assume_init() };
        let boot = unsafe { boot.assume_init() };
        if native.ki_structsize as usize != length
            || native.ki_pid != pid as i32
            || native.ki_start.tv_sec <= 0
            || !(0..1_000_000).contains(&native.ki_start.tv_usec)
            || boot.tv_sec <= 0
            || !(0..1_000_000).contains(&boot.tv_usec)
        {
            return Err(retained());
        }
        Ok(Self {
            pid,
            birth_sec: native.ki_start.tv_sec as u64,
            birth_usec: native.ki_start.tv_usec as u64,
            boot_sec: boot.tv_sec as u64,
            boot_usec: boot.tv_usec as u64,
            real_uid: native.ki_ruid,
            effective_uid: native.ki_uid,
        })
    }
}

#[derive(Clone, Serialize, Deserialize, Eq, PartialEq)]
struct Provider {
    path: PathBuf,
    dev: u64,
    ino: u64,
    rdev: u64,
    bytes: u64,
}

impl Provider {
    fn capture(path: &Path, backend: crate::VolumeType, physical: bool) -> AppResult<Self> {
        let canonical =
            fs::canonicalize(path).map_err(|e| AppError::io("Resolve LKL provider", e))?;
        let m = fs::symlink_metadata(path).map_err(|e| AppError::io("Inspect LKL provider", e))?;
        let name = path.to_str().ok_or_else(retained)?;
        let allowed = if backend == crate::VolumeType::Geli && physical {
            name.strip_prefix("/dev/")
                .and_then(|s| s.strip_suffix(".eli"))
                .is_some_and(|s| {
                    !s.is_empty()
                        && !s.starts_with(['.', '-'])
                        && s.bytes()
                            .all(|b| b.is_ascii_alphanumeric() || b"_.-".contains(&b))
                })
        } else {
            name.strip_prefix("/dev/md")
                .and_then(|s| match backend {
                    crate::VolumeType::Geli => s.strip_suffix(".eli"),
                    crate::VolumeType::Veracrypt => Some(s),
                    _ => None,
                })
                .is_some_and(|s| {
                    s.parse::<u32>()
                        .ok()
                        .is_some_and(|n| n <= i32::MAX as u32 && n.to_string() == s)
                })
        };
        if canonical != path
            || !m.file_type().is_char_device()
            || m.uid() != 0
            || m.mode() & 0o022 != 0
            || !allowed
        {
            return Err(retained());
        }
        let geometry = exec("/usr/sbin/diskinfo", &args(&[name]), None)?;
        let fields: Vec<_> = geometry.split_whitespace().collect();
        let bytes = fields
            .get(2)
            .and_then(|x| x.parse::<u64>().ok())
            .ok_or_else(retained)?;
        let sectors = fields
            .get(3)
            .and_then(|x| x.parse::<u64>().ok())
            .ok_or_else(retained)?;
        if geometry.lines().filter(|s| !s.trim().is_empty()).count() != 1
            || fields.first().copied() != Some(name)
            || fields.get(1).copied() != Some("512")
            || bytes == 0
            || sectors.checked_mul(512) != Some(bytes)
        {
            return Err(retained());
        }
        Ok(Self {
            path: path.into(),
            dev: m.dev(),
            ino: m.ino(),
            rdev: m.rdev(),
            bytes,
        })
    }
}

#[derive(Clone, Serialize, Deserialize)]
pub(in crate::bsd) struct Lease {
    directory: PathBuf,
    directory_identity: Identity,
    component: PathBuf,
    component_sha256: String,
    provider: Provider,
    source: PathBuf,
    source_identity: Identity,
    backing: Option<String>,
    #[serde(default = "geli_backend")]
    backend: crate::VolumeType,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    veracrypt_binding: Option<String>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    physical_binding: Option<String>,
    target: PathBuf,
    underlay: Identity,
    payload_uid: u32,
    filesystem: String,
    process: Option<Process>,
    // Root-private Registry data. Never expose the session nonce in API/output.
    running_context: Option<Vec<u8>>,
}

fn geli_backend() -> crate::VolumeType {
    crate::VolumeType::Geli
}

fn veracrypt_binding(session: &Session) -> AppResult<Option<String>> {
    session
        .veracrypt_proof
        .as_ref()
        .map(|proof| {
            let bytes = serde_json::to_vec(proof)
                .map_err(|e| AppError::new(format!("Encode native VeraCrypt binding: {e}")))?;
            Ok(crate::sha256::hex_digest(&bytes))
        })
        .transpose()
}

fn physical_binding(session: &Session) -> AppResult<Option<String>> {
    session
        .physical
        .as_ref()
        .map(|proof| {
            let bytes = serde_json::to_vec(proof)
                .map_err(|e| AppError::new(format!("Encode native physical binding: {e}")))?;
            Ok(crate::sha256::hex_digest(&bytes))
        })
        .transpose()
}

#[derive(Deserialize)]
struct Reply {
    rpc: String,
    verified: bool,
    state: u32,
    flags: u32,
    checks: u64,
    error: u32,
    wait_kind: u32,
    wait_value: u32,
    guardian_pid: u64,
    worker_pid: u64,
    native_fsid: [u64; 2],
    uid: u64,
    rpc_uid: u32,
    guardian_uid: u32,
}

fn retained() -> AppError {
    AppError::new("FreeBSD guardian ownership or live completion is unverified; preserve its encrypted session.")
}

fn word(frame: &[u8], offset: usize, length: usize) -> u64 {
    frame[offset..offset + length]
        .iter()
        .fold(0, |n, b| (n << 8) | u64::from(*b))
}

fn component_hash(path: &Path) -> AppResult<String> {
    crate::trusted_privileged_executable(path)?;
    let bytes = crate::trust::trusted_runtime_file(path, 128 * 1024 * 1024)?;
    Ok(crate::sha256::hex_digest(&bytes))
}

impl Lease {
    fn reserve(
        registry: &Registry,
        session: &Session,
        target: &Path,
        filesystem: &str,
    ) -> AppResult<Self> {
        super::super::require_root()?;
        let owner = crate::new_filesystem::invoking_owner()?;
        if owner.uid == 0
            || !matches!(filesystem, "xfs" | "btrfs")
            || session.readonly
            || !matches!(
                session.backend,
                crate::VolumeType::Geli | crate::VolumeType::Veracrypt
            )
        {
            return Err(retained());
        }
        // Native mapping and original file/GPT/serial identity must already
        // belong to this journal before the external driver can acquire it.
        super::super::verify_session(session)?;
        let component = PathBuf::from(COMPONENT);
        let component_sha256 = component_hash(&component)?;
        if exec(COMPONENT, &args(&["--freebsd-guardian-version"]), None)?.trim() != MARKER {
            return Err(retained());
        }
        let provider = Provider::capture(
            Path::new(session.mapped.as_deref().ok_or_else(retained)?),
            session.backend,
            session.physical.is_some(),
        )?;
        if fs::canonicalize(target).map_err(|e| AppError::io("Resolve LKL target", e))? != target {
            return Err(retained());
        }
        let m =
            fs::symlink_metadata(target).map_err(|e| AppError::io("Inspect LKL underlay", e))?;
        if !m.is_dir() || m.uid() != owner.uid || m.mode() & 0o7777 != 0o700 {
            return Err(AppError::new("The FreeBSD guardian requires an empty private mountpoint owned by the invoking user."));
        }
        crate::trust::trusted_runtime_directory(target.parent().ok_or_else(retained)?)?;
        let vc_binding = veracrypt_binding(session)?;
        if (session.backend == crate::VolumeType::Geli
            && (session.backing.is_none() || vc_binding.is_some()))
            || (session.backend == crate::VolumeType::Veracrypt
                && (session.backing.is_some() || vc_binding.is_none()))
        {
            return Err(retained());
        }
        let directory = registry.directory.join(format!("guardian-{}", session.id));
        fs::DirBuilder::new()
            .mode(0o700)
            .create(&directory)
            .map_err(|e| AppError::io("Reserve FreeBSD guardian directory", e))?;
        private_owned(&directory, true)?;
        crate::trust::trusted_runtime_directory(&directory)?;
        sync_directory(&registry.directory)?;
        Ok(Self {
            directory_identity: Identity::read(&directory)?,
            directory,
            component,
            component_sha256,
            provider,
            source: session.source.clone(),
            source_identity: session.identity.clone(),
            backing: session.backing.clone(),
            backend: session.backend,
            veracrypt_binding: vc_binding,
            physical_binding: physical_binding(session)?,
            target: target.into(),
            underlay: Identity::from_metadata(&m)?,
            payload_uid: owner.uid,
            filesystem: filesystem.into(),
            process: None,
            running_context: None,
        })
    }

    fn check(&self) -> AppResult<()> {
        private_owned(&self.directory, true)?;
        crate::trust::trusted_runtime_directory(&self.directory)?;
        if !self.directory_identity.matches(&self.directory)
            || self.component != Path::new(COMPONENT)
            || component_hash(&self.component)? != self.component_sha256
        {
            return Err(retained());
        }
        Ok(())
    }

    fn check_session(&self, registry: &Registry, session: &Session) -> AppResult<()> {
        let vc_binding = veracrypt_binding(session)?;
        if let Some(proof) = &session.physical {
            proof.verify(&session.source)?;
        }
        if session.backend != self.backend
            || !matches!(
                self.backend,
                crate::VolumeType::Geli | crate::VolumeType::Veracrypt
            )
            || self.backend == crate::VolumeType::Geli && self.veracrypt_binding.is_some()
            || self.backend == crate::VolumeType::Veracrypt
                && (self.veracrypt_binding.is_none()
                    || vc_binding
                        .as_ref()
                        .is_some_and(|proof| Some(proof) != self.veracrypt_binding.as_ref())
                    || session.mapped.is_some() && vc_binding.is_none())
            || session.readonly
            || physical_binding(session)? != self.physical_binding
            || !self.source_identity.matches(&session.source)
            || !matches!(self.filesystem.as_str(), "xfs" | "btrfs")
            || self.payload_uid == 0
            || self.directory != registry.directory.join(format!("guardian-{}", session.id))
            || self.source != session.source
            || self.source_identity.dev != session.identity.dev
            || self.source_identity.ino != session.identity.ino
            || session
                .backing
                .as_ref()
                .is_some_and(|b| Some(b) != self.backing.as_ref())
            || session
                .mapped
                .as_ref()
                .is_some_and(|m| Path::new(m) != self.provider.path)
            || session.mapped.is_some()
                && self.backend == crate::VolumeType::Geli
                && session.backing.is_none()
            || session
                .intended_mountpoint
                .as_ref()
                .is_some_and(|target| target != &self.target)
            || self
                .running_context
                .as_ref()
                .is_none_or(|bytes| bytes.len() != FRAME)
        {
            return Err(retained());
        }
        self.check()
    }

    fn matches_mount(&self, mounted: &super::super::Mounted) -> bool {
        let Some(context) = self.running_context.as_deref().filter(|b| b.len() == FRAME) else {
            return false;
        };
        let fsid: Vec<_> = [word(context, 216, 8), word(context, 224, 8)]
            .iter()
            .flat_map(|word| (*word as u32).to_ne_bytes())
            .collect();
        mounted.target == self.target
            && mounted.source == self.provider.path
            && mounted.filesystem == "fusefs"
            && !mounted.readonly
            && mounted.fsid == fsid
    }

    fn spawn(&mut self) -> AppResult<Child> {
        self.check()?;
        let log = OpenOptions::new()
            .write(true)
            .create_new(true)
            .mode(0o600)
            .custom_flags(libc::O_NOFOLLOW)
            .open(self.directory.join("launcher.log"))
            .map_err(|e| AppError::io("Create native guardian launch log", e))?;
        let stderr = log
            .try_clone()
            .map_err(|e| AppError::io("Duplicate guardian log", e))?;
        let child = Command::new(&self.component)
            .arg("--guardian-root-v3")
            .arg(&self.directory)
            .arg(&self.provider.path)
            .arg(&self.target)
            .arg(&self.filesystem)
            .arg(self.payload_uid.to_string())
            .env_clear()
            .env(
                "PATH",
                "/sbin:/bin:/usr/sbin:/usr/bin:/usr/local/sbin:/usr/local/bin",
            )
            .env("LANG", "C")
            .env("LC_ALL", "C")
            .stdin(Stdio::null())
            .stdout(log)
            .stderr(stderr)
            .spawn()
            .map_err(|e| AppError::io("Start owned FreeBSD guardian", e))?;
        // On failure the caller retains the reserved lease; no "not spawned"
        // inference may authorize provider release after a child was published.
        self.process = Some(Process::capture(child.id())?);
        Ok(child)
    }

    fn initial_context(&self, bytes: &[u8], status: &fs::Metadata) -> AppResult<()> {
        let p = self.process.as_ref().ok_or_else(retained)?;
        if bytes.len() != FRAME
            || &bytes[..4] != b"LFG2"
            || word(bytes, 12, 2) != 2
            || word(bytes, 104, 8) != u64::from(self.payload_uid)
            || word(bytes, 112, 8) != u64::from(p.pid)
            || word(bytes, 120, 8) != p.birth_sec
            || word(bytes, 128, 8) != p.birth_usec
            || word(bytes, 88, 8) != p.boot_sec
            || word(bytes, 96, 8) != p.boot_usec
            || p.real_uid != 0
            || p.effective_uid != 0
            || word(bytes, 160, 8) != status.dev()
            || word(bytes, 168, 8) != status.ino()
            || word(bytes, 176, 8) != self.provider.dev
            || word(bytes, 184, 8) != self.provider.ino
            || word(bytes, 192, 8) != self.provider.bytes
            || word(bytes, 200, 8) != self.provider.rdev
            || word(bytes, 208, 4) != 2
            || word(bytes, 304, 4) != 512
            || word(bytes, 308, 4) != 0
            || word(bytes, 212, 4) != if self.filesystem == "xfs" { 2 } else { 3 }
            || word(bytes, 232, 8) != self.underlay.dev
            || word(bytes, 240, 8) != self.underlay.ino
            || bytes[248..280]
                .iter()
                .map(|b| format!("{b:02x}"))
                .collect::<String>()
                != self.component_sha256
        {
            return Err(retained());
        }
        let worker_pid = u32::try_from(word(bytes, 136, 8)).map_err(|_| retained())?;
        let worker = Process::capture(worker_pid)?;
        if worker.real_uid != self.payload_uid
            || worker.effective_uid != self.payload_uid
            || worker.birth_sec != word(bytes, 144, 8)
            || worker.birth_usec != word(bytes, 152, 8)
            || worker.boot_sec != p.boot_sec
            || worker.boot_usec != p.boot_usec
        {
            return Err(retained());
        }
        Ok(())
    }

    fn wait_ready(&mut self, child: &mut Child) -> AppResult<()> {
        let start = Instant::now();
        while start.elapsed() < Duration::from_secs(45) {
            if child
                .try_wait()
                .map_err(|e| AppError::io("Observe owned guardian", e))?
                .is_some()
            {
                return Err(retained());
            }
            let status = self.directory.join("status");
            match OpenOptions::new()
                .read(true)
                .custom_flags(libc::O_NOFOLLOW)
                .open(&status)
            {
                Err(e) if e.kind() == std::io::ErrorKind::NotFound => (),
                Err(e) => return Err(AppError::io("Open guardian discovery context", e)),
                Ok(file) => {
                    let m = file
                        .metadata()
                        .map_err(|e| AppError::io("Inspect guardian context", e))?;
                    if !m.is_file()
                        || m.uid() != 0
                        || m.mode() & 0o7777 != 0o600
                        || m.nlink() != 1
                        || m.len() > FRAME as u64
                    {
                        return Err(retained());
                    }
                    let mut bytes = Vec::new();
                    file.take((FRAME + 1) as u64)
                        .read_to_end(&mut bytes)
                        .map_err(|e| AppError::io("Read bounded guardian context", e))?;
                    if bytes.len() == FRAME {
                        if word(&bytes, 12, 2) == 5 || word(&bytes, 20, 4) != 0 {
                            return Err(retained());
                        }
                        if word(&bytes, 12, 2) == 2 {
                            self.initial_context(&bytes, &m)?;
                            self.running_context = Some(bytes);
                            let reply = self.rpc("query")?;
                            if reply.state != 2 {
                                return Err(retained());
                            }
                            let expected_fsid: Vec<_> = reply
                                .native_fsid
                                .iter()
                                .flat_map(|word| (*word as u32).to_ne_bytes())
                                .collect();
                            let matches = super::super::mounts()?
                                .iter()
                                .filter(|m| m.target == self.target)
                                .filter(|m| {
                                    m.source == self.provider.path
                                        && m.filesystem == "fusefs"
                                        && !m.readonly
                                        && m.fsid == expected_fsid
                                })
                                .count();
                            if matches != 1 {
                                return Err(retained());
                            }
                            return Ok(());
                        }
                    }
                }
            }
            std::thread::sleep(Duration::from_millis(25));
        }
        // A timeout retains its actual child and source, without sending a signal.
        Err(retained())
    }

    fn rpc(&self, operation: &str) -> AppResult<Reply> {
        let context = self
            .running_context
            .as_deref()
            .filter(|b| b.len() == FRAME)
            .ok_or_else(retained)?;
        self.check()?;
        let directory = self.directory.to_str().ok_or_else(retained)?;
        let text = super::super::exec_in_locale(
            COMPONENT,
            &args(&["--rpc-root-bound-v2", directory, operation]),
            Some(context),
            "C",
            None,
            Duration::from_secs(10),
            None,
        )?;
        let reply: Reply = serde_json::from_str(&text).map_err(|_| retained())?;
        if reply.rpc != operation
            || !reply.verified
            || reply.error != 0
            || reply.uid != u64::from(self.payload_uid)
            || reply.rpc_uid != 0
            || reply.guardian_uid != 0
            || reply.guardian_pid != word(context, 112, 8)
            || reply.worker_pid != word(context, 136, 8)
            || reply.native_fsid != [word(context, 216, 8), word(context, 224, 8)]
        {
            return Err(retained());
        }
        Ok(reply)
    }

    pub(in crate::bsd) fn released(&self) -> AppResult<()> {
        let start = Instant::now();
        while start.elapsed() < Duration::from_secs(45) {
            let reply = self.rpc("close")?;
            if reply.state == 6 {
                if reply.flags == 127
                    && reply.checks == 1023
                    && reply.wait_kind == 1
                    && reply.wait_value == 0
                {
                    return Ok(());
                }
                return Err(retained());
            }
            if !matches!(reply.state, 2..=4) {
                return Err(retained());
            }
            std::thread::sleep(Duration::from_millis(25));
        }
        Err(retained())
    }

    pub(in crate::bsd) fn retire(&self) -> AppResult<()> {
        let reply = self.rpc("retire")?;
        if reply.state != 7
            || reply.flags != 127
            || reply.checks != 1023
            || reply.wait_kind != 1
            || reply.wait_value != 0
        {
            return Err(retained());
        }
        Ok(())
    }
}

/// Journal reservation, then the published child identity, then independently
/// checked RUNNING context. Any intermediate error retains that journal.
pub(in crate::bsd) fn mount(
    registry: &Registry,
    session: &mut Session,
    target: &Path,
    filesystem: &str,
) -> AppResult<()> {
    let lease = Lease::reserve(registry, session, target, filesystem)?;
    session.freebsd_guardian = Some(lease);
    registry.save(session)?;
    let lease = session.freebsd_guardian.as_mut().ok_or_else(retained)?;
    let mut child = lease.spawn()?;
    registry.save(session)?;
    session
        .freebsd_guardian
        .as_mut()
        .ok_or_else(retained)?
        .wait_ready(&mut child)?;
    registry.save(session)
}

/// Recover only a live, independently bound mount whose journal publication was
/// interrupted. A cached positive mount row is discovery; the native guardian
/// still supplies every release/absence/owned-wait proof before outer detach.
pub(in crate::bsd) fn reconcile(registry: &Registry, session: &mut Session) -> AppResult<()> {
    let Some(lease) = session.freebsd_guardian.as_ref() else {
        return Ok(());
    };
    lease.check_session(registry, session)?;
    let reply = lease.rpc("query")?;
    if !matches!(reply.state, 2..=4 | 6) || session.mapped.is_none() && reply.state != 6 {
        return Err(retained());
    }
    if reply.state == 6
        && (reply.flags != 127
            || reply.checks != 1023
            || reply.wait_kind != 1
            || reply.wait_value != 0)
    {
        return Err(retained());
    }
    if let Some(mapped) = &session.mapped {
        if Path::new(mapped).exists() {
            if Provider::capture(
                Path::new(mapped),
                session.backend,
                session.physical.is_some(),
            )? != lease.provider
            {
                return Err(retained());
            }
        } else {
            if reply.state != 6 {
                return Err(retained());
            }
            match session.backend {
                crate::VolumeType::Geli
                    if matches!(session.freebsd_detach, Some(super::DetachIntent::Geli)) =>
                {
                    ()
                }
                crate::VolumeType::Veracrypt => {
                    let proof = session.veracrypt_proof.as_ref().ok_or_else(retained)?;
                    // Reuse the existing source/auxiliary-generation/kernel-md
                    // recovery proof; vanished paths alone authorize nothing.
                    super::super::veracrypt::verify_recovery_proof(&session.source, mapped, proof)?;
                }
                _ => return Err(retained()),
            }
        }
    }
    let current = super::super::mounts()?;
    if let Some(now) = current.iter().find(|m| m.target == lease.target) {
        if reply.state == 6
            || !lease.matches_mount(now)
            || session
                .mounted
                .as_ref()
                .is_some_and(|recorded| recorded != now)
        {
            return Err(retained());
        }
        if session.mounted.is_none() {
            if session.intended_mountpoint.as_ref() != Some(&lease.target) {
                return Err(retained());
            }
            session.mounted = Some(now.clone());
            registry.save(session)?;
        }
    } else if session
        .mounted
        .as_ref()
        .is_some_and(|m| !lease.matches_mount(m))
    {
        return Err(retained());
    }
    Ok(())
}

pub(in crate::bsd) fn released(session: &Session) -> AppResult<()> {
    if let Some(lease) = &session.freebsd_guardian {
        lease.released()?;
    }
    Ok(())
}

pub(in crate::bsd) fn retire(registry: &Registry, session: &mut Session) -> AppResult<()> {
    let Some(lease) = session.freebsd_guardian.as_ref() else {
        return Ok(());
    };
    if session.mapped.is_some() || session.backing.is_some() || session.mounted.is_some() {
        return Err(retained());
    }
    lease.check_session(registry, session)?;
    lease.retire()?;
    session.freebsd_guardian = None;
    registry.save(session)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn old_session() -> Session {
        serde_json::from_value(serde_json::json!({
            "version": 1, "id": "guardian-compatibility", "backend": "geli",
            "source": "/tmp/recorded-encrypted-fixture", "identity": {"dev": 1, "ino": 2},
            "backing": "md9999", "mapped": "/dev/md9999.eli", "mounted": null,
            "readonly": false
        }))
        .unwrap()
    }

    #[test]
    fn legacy_sessions_keep_their_schema_and_guardian_ownership_never_falls_through_cleanup() {
        let mut session = old_session();
        assert!(session.freebsd_guardian.is_none());
        assert!(serde_json::to_value(&session)
            .unwrap()
            .get("freebsd_guardian")
            .is_none());
        let work = tempfile::tempdir().unwrap();
        let registry = Registry {
            directory: work.path().into(),
            _lock: std::fs::File::create(work.path().join("lock")).unwrap(),
        };
        session.freebsd_guardian = Some(Lease {
            directory: work.path().join("guardian-private"),
            directory_identity: Identity { dev: 3, ino: 4 },
            component: COMPONENT.into(),
            component_sha256: "a".repeat(64),
            provider: Provider {
                path: "/dev/md9999.eli".into(),
                dev: 5,
                ino: 6,
                rdev: 7,
                bytes: 512,
            },
            source: session.source.clone(),
            source_identity: session.identity.clone(),
            backing: session.backing.clone(),
            backend: crate::VolumeType::Geli,
            veracrypt_binding: None,
            physical_binding: None,
            target: work.path().join("target"),
            underlay: Identity { dev: 8, ino: 9 },
            payload_uid: 1300,
            filesystem: "xfs".into(),
            process: None,
            running_context: None,
        });
        registry.save(&session).unwrap();
        let before = fs::read(registry.path(&session)).unwrap();
        let recovered = super::super::super::cleanup(&registry, &mut session).unwrap_err();
        assert!(recovered.message.contains("guardian"));
        assert_eq!(fs::read(registry.path(&session)).unwrap(), before);
        assert_eq!(session.mapped.as_deref(), Some("/dev/md9999.eli"));
        assert!(session.freebsd_guardian.is_some());
    }

    #[test]
    fn native_process_identity_is_stable_and_bound_to_this_boot() {
        let p = Process::capture(std::process::id()).unwrap();
        assert_eq!(Process::capture(p.pid).unwrap(), p);
        assert_eq!(p.real_uid, unsafe { libc::getuid() });
        assert_eq!(p.effective_uid, unsafe { libc::geteuid() });
        assert!(p.boot_sec <= p.birth_sec);
        assert!(Process::capture(0).is_err());
        assert!(Process::capture(u32::MAX).is_err());
    }

    #[test]
    #[ignore = "requires installed root-controlled native guardian5, root test ELF, idle registry and disposable native GELI/VeraCrypt fixtures"]
    fn native_new_filesystem_owner_and_persisted_core_bootstrap() {
        use super::super::super::{Credential, Mounted};
        use crate::CreateFilesystem;
        use std::io::Write;
        use std::os::fd::AsRawFd;
        use std::os::unix::fs::PermissionsExt;
        use std::os::unix::process::CommandExt;
        super::super::super::require_root().unwrap();
        let backend = match std::env::var("LURKER_GUARDIAN_NATIVE_BACKEND").as_deref() {
            Ok("geli") | Err(_) => crate::VolumeType::Geli,
            Ok("veracrypt") => crate::VolumeType::Veracrypt,
            _ => panic!("Unsupported native test transport"),
        };
        let device_plan: Option<serde_json::Value> =
            std::env::var_os("LURKER_GUARDIAN_NATIVE_DEVICE_PLAN").map(|path| {
                let bytes =
                    crate::trust::trusted_runtime_file(Path::new(&path), 64 * 1024).unwrap();
                let plan: serde_json::Value = serde_json::from_slice(&bytes).unwrap();
                assert_eq!(plan["serial"], "lurker-hf28-freebsd");
                let disk = Path::new(plan["disk"].as_str().unwrap());
                // The product selection API deliberately rejects a whole disk
                // with a partition table. Inspect this test disk read-only;
                // each selected partition still uses that API below.
                assert_eq!(fs::canonicalize(disk).unwrap(), disk);
                let metadata = fs::symlink_metadata(disk).unwrap();
                assert!(metadata.file_type().is_char_device());
                assert_eq!(metadata.uid(), 0);
                let geometry = exec("/usr/sbin/diskinfo", &[disk.into()], None).unwrap();
                let fields: Vec<_> = geometry.split_whitespace().collect();
                assert_eq!(
                    &fields[..3],
                    &[disk.to_str().unwrap(), "512", "25769803776"]
                );
                let listing = exec(
                    "/sbin/geom",
                    &args(&["-p", disk.file_name().unwrap().to_str().unwrap()]),
                    None,
                )
                .unwrap();
                assert_eq!(
                    listing
                        .lines()
                        .filter(|line| line.trim() == "ident: lurker-hf28-freebsd")
                        .count(),
                    1
                );
                plan
            });
        let owner = crate::new_filesystem::invoking_owner().unwrap();
        assert_eq!(owner.uid, 1300);
        let registry = Registry::open().unwrap();
        assert!(registry.records().unwrap().is_empty());
        let targets = Path::new("/var/run/lurker-core-guardian-init-20261128");
        match fs::DirBuilder::new().mode(0o711).create(targets) {
            Ok(()) => sync_directory(targets.parent().unwrap()).unwrap(),
            Err(e) if e.kind() == std::io::ErrorKind::AlreadyExists => (),
            Err(e) => panic!("create root-managed init parent: {e}"),
        }
        crate::trust::trusted_runtime_directory(targets).unwrap();
        // keep() precedes any resource acquisition. Panic must preserve files,
        // native sessions, guardians and mounts without recursive cleanup.
        let work = tempfile::Builder::new()
            .prefix("core-guardian-new-fs-")
            .tempdir_in("/srv/lurker-fresh-20261127")
            .unwrap()
            .keep();
        fs::set_permissions(&work, fs::Permissions::from_mode(0o700)).unwrap();
        println!("CORE_GUARDIAN_FIXTURE={}", work.display());
        let payload_script = Path::new("/usr/local/libexec/lurker-native-fresh-20261127-final-scripts/native-caller-payload.py");
        let payload_helper = payload_script.with_file_name("test-mounted-payload.py");
        let mut receipt = serde_json::json!({"scope": "native core new-format/owner/persistence/recovery control; installed product and device admission qualification are separate", "fixture": work,
            "component_sha256": component_hash(Path::new(COMPONENT)).unwrap(),
            "payload_script_sha256": crate::sha256::hex_digest(&crate::trust::trusted_runtime_file(payload_script, 1024 * 1024).unwrap()),
            "payload_helper_sha256": crate::sha256::hex_digest(&crate::trust::trusted_runtime_file(&payload_helper, 1024 * 1024).unwrap()),
            "backend": backend, "device_plan": device_plan, "rows": [], "status": "running"});
        let write_receipt = |value: &serde_json::Value| {
            let bytes = serde_json::to_vec_pretty(value).unwrap();
            let mut file = OpenOptions::new()
                .write(true)
                .create(true)
                .truncate(true)
                .mode(0o600)
                .open(work.join("result.json"))
                .unwrap();
            file.write_all(&bytes).unwrap();
            file.sync_all().unwrap();
        };
        write_receipt(&receipt);
        for selected in [CreateFilesystem::Xfs, CreateFilesystem::Btrfs] {
            let filesystem = selected.as_str();
            let root = work.join(filesystem);
            fs::create_dir(&root).unwrap();
            let planned = device_plan.as_ref().map(|plan| {
                let name = if backend == crate::VolumeType::Geli {
                    "geli"
                } else {
                    "veracrypt"
                };
                let path = PathBuf::from(plan[name][filesystem].as_str().unwrap());
                let stem = format!("{}p", plan["disk"].as_str().unwrap());
                let unit = path.to_str().unwrap().strip_prefix(&stem).unwrap();
                assert!(!unit.is_empty() && unit.bytes().all(|b| b.is_ascii_digit()));
                path
            });
            let image = planned
                .clone()
                .unwrap_or_else(|| root.join("encrypted.img"));
            let file = if planned.is_none() {
                let file = OpenOptions::new()
                    .read(true)
                    .write(true)
                    .create_new(true)
                    .mode(0o600)
                    .open(&image)
                    .unwrap();
                file.set_len(
                    (if selected == CreateFilesystem::Xfs {
                        512u64
                    } else {
                        2048
                    }) * 1024
                        * 1024
                        + 512,
                )
                .unwrap();
                file.sync_all().unwrap();
                Some(file)
            } else {
                None
            };
            let keyfile = root.join("test.key");
            let mut secret = [0u8; 64];
            std::fs::File::open("/dev/urandom")
                .unwrap()
                .read_exact(&mut secret)
                .unwrap();
            let mut key = OpenOptions::new()
                .write(true)
                .create_new(true)
                .mode(0o600)
                .open(&keyfile)
                .unwrap();
            key.write_all(&secret).unwrap();
            key.sync_all().unwrap();
            secret.fill(0);
            let credential = Credential::Keyfile(keyfile);
            let target = tempfile::Builder::new()
                .prefix("lfbg-core-init-")
                .tempdir_in(targets)
                .unwrap()
                .keep();
            // This is a newly created, unmounted underlay, before acquisition.
            fs::set_permissions(&target, fs::Permissions::from_mode(0o700)).unwrap();
            let underlay = OpenOptions::new()
                .read(true)
                .custom_flags(libc::O_DIRECTORY | libc::O_NOFOLLOW)
                .open(&target)
                .unwrap();
            assert_eq!(
                unsafe { libc::fchown(underlay.as_raw_fd(), owner.uid, owner.gid) },
                0
            );
            let target_metadata = underlay.metadata().unwrap();
            assert_eq!(target_metadata.uid(), 1300);
            assert_eq!(target_metadata.mode() & 0o7777, 0o700);
            drop(underlay);
            let index = receipt["rows"].as_array().unwrap().len();
            receipt["rows"].as_array_mut().unwrap().push(serde_json::json!({"filesystem": filesystem, "image": image, "target": target, "phases": [], "status": "running"}));
            write_receipt(&receipt);
            for operation in ["write", "append", "verify"] {
                let captured = if planned.is_some() {
                    let info = super::super::physical_device(&image).unwrap();
                    let metadata = info.metadata_id.as_ref().unwrap();
                    assert!(metadata.contains("gpt:") && metadata.contains("lurker-hf28-freebsd"));
                    super::super::super::physical::ensure_idle(&image).unwrap();
                    Some(super::super::super::physical::capture(&image).unwrap())
                } else {
                    None
                };
                let backing = if backend == crate::VolumeType::Geli && planned.is_some() {
                    Some(image.to_str().unwrap().to_owned())
                } else if backend == crate::VolumeType::Geli {
                    Some(super::super::attach_file(&image, false).unwrap())
                } else {
                    None
                };
                let mut session = old_session();
                session.backend = backend;
                session.id = super::super::super::unique_id();
                session.source = image.clone();
                if let Some((identity, proof)) = captured {
                    session.identity = identity;
                    session.physical = Some(proof);
                } else {
                    session.identity = Identity::read(&image).unwrap();
                }
                session.backing = backing.clone();
                session.mapped = None;
                session.intended_mountpoint = Some(target.clone());
                registry.save(&session).unwrap();
                if operation == "write" {
                    if backend == crate::VolumeType::Geli {
                        super::super::format_with_filesystem(
                            backing.as_deref().unwrap(),
                            crate::CreateCipher::Aes,
                            &credential,
                            Some(selected),
                        )
                        .unwrap();
                    } else if planned.is_some() {
                        super::super::super::veracrypt::format_physical_with_managed(
                            &image,
                            crate::CreateCipher::Aes,
                            &credential,
                            &super::super::super::managed_veracrypt(&registry).unwrap(),
                        )
                        .unwrap();
                    } else {
                        super::super::super::veracrypt::format_with_managed(
                            &image,
                            file.as_ref().unwrap().metadata().unwrap().len() / (1024 * 1024),
                            crate::CreateCipher::Aes,
                            &credential,
                            &super::super::super::managed_veracrypt(&registry).unwrap(),
                        )
                        .unwrap();
                    }
                }
                let mapped = if backend == crate::VolumeType::Geli {
                    super::super::unlock(backing.as_deref().unwrap(), false, &credential).unwrap()
                } else {
                    super::super::super::veracrypt::unlock_with_managed(
                        &image,
                        false,
                        &credential,
                        &super::super::super::managed_veracrypt(&registry).unwrap(),
                    )
                    .unwrap()
                };
                session.mapped = Some(mapped.clone());
                if backend == crate::VolumeType::Veracrypt {
                    super::super::super::capture_veracrypt_recovery(&registry, &mut session)
                        .unwrap();
                }
                registry.save(&session).unwrap();
                if operation == "write" {
                    super::super::make_selected_filesystem(&mapped, Some(selected)).unwrap();
                }
                if operation == "write" {
                    super::super::super::initialize_new_filesystem_owner(
                        &registry,
                        &mut session,
                        owner,
                    )
                    .unwrap();
                } else {
                    mount(&registry, &mut session, &target, filesystem).unwrap();
                    let mounted: Mounted = super::super::super::mounts()
                        .unwrap()
                        .into_iter()
                        .find(|m| m.target == target)
                        .unwrap();
                    session.mounted = Some(mounted);
                    registry.save(&session).unwrap();
                }
                let active_target = session.mounted.as_ref().unwrap().target.clone();
                let root_fd = OpenOptions::new()
                    .read(true)
                    .custom_flags(libc::O_DIRECTORY | libc::O_NOFOLLOW)
                    .open(&active_target)
                    .unwrap();
                // Create has already initialized the new root through production
                // code; only ordinary reopen observes preexisting ownership.
                let initial_uid = (operation != "write").then(|| root_fd.metadata().unwrap().uid());
                let root_metadata = root_fd.metadata().unwrap();
                assert_eq!(
                    (
                        root_metadata.uid(),
                        root_metadata.gid(),
                        root_metadata.mode() & 0o7777
                    ),
                    (owner.uid, owner.gid, 0o700)
                );
                drop(root_fd);
                // Discard the in-memory lease and use the actual root journal.
                let id = session.id.clone();
                drop(session);
                let mut saved = registry
                    .records()
                    .unwrap()
                    .into_iter()
                    .find(|s| s.id == id)
                    .unwrap();
                let lease = saved.freebsd_guardian.as_ref().unwrap();
                assert_eq!(lease.rpc("query").unwrap().state, 2);
                let pid = lease.process.as_ref().unwrap().pid;
                let worker_pid = word(lease.running_context.as_ref().unwrap(), 136, 8);
                let credentials = exec(
                    "/usr/bin/procstat",
                    &args(&["-s", &worker_pid.to_string()]),
                    None,
                )
                .unwrap();
                let mut rows = credentials.lines();
                let keys: Vec<_> = rows.next().unwrap().split_whitespace().collect();
                let values: Vec<_> = rows.next().unwrap().split_whitespace().collect();
                let ids: std::collections::BTreeMap<_, _> =
                    keys.iter().copied().zip(values.iter().copied()).collect();
                for key in ["EUID", "RUID", "SVUID", "EGID", "RGID", "SVGID"] {
                    assert_eq!(ids[key], "1300");
                }
                let payload = exec(
                    "/usr/local/bin/sudo",
                    &[
                        "-n".into(),
                        "-u".into(),
                        "#1300".into(),
                        "/usr/local/bin/python3.14".into(),
                        payload_script.as_os_str().into(),
                        operation.into(),
                        active_target.as_os_str().into(),
                        "/srv/lurker-fresh-20261127/payload".into(),
                    ],
                    None,
                )
                .unwrap();
                let proof: serde_json::Value = serde_json::from_str(&payload).unwrap();
                assert_eq!(proof["real_uid"], 1300);
                assert_eq!(proof["effective_uid"], 1300);
                let original_record = fs::read(registry.path(&saved)).unwrap();
                let mut mismatched = saved.clone();
                mismatched
                    .freebsd_guardian
                    .as_mut()
                    .unwrap()
                    .source_identity
                    .ino ^= 1;
                assert!(super::super::super::cleanup(&registry, &mut mismatched).is_err());
                assert_eq!(fs::read(registry.path(&saved)).unwrap(), original_record);
                assert_eq!(
                    saved
                        .freebsd_guardian
                        .as_ref()
                        .unwrap()
                        .rpc("query")
                        .unwrap()
                        .state,
                    2
                );
                if planned.is_some() {
                    let mut wrong_physical = saved.clone();
                    wrong_physical
                        .freebsd_guardian
                        .as_mut()
                        .unwrap()
                        .physical_binding = Some("0".repeat(64));
                    assert!(super::super::super::cleanup(&registry, &mut wrong_physical).is_err());
                    assert_eq!(fs::read(registry.path(&saved)).unwrap(), original_record);
                    assert_eq!(
                        saved
                            .freebsd_guardian
                            .as_ref()
                            .unwrap()
                            .rpc("query")
                            .unwrap()
                            .state,
                        2
                    );
                }
                if backend == crate::VolumeType::Veracrypt {
                    let mut wrong_proof = saved.clone();
                    wrong_proof
                        .freebsd_guardian
                        .as_mut()
                        .unwrap()
                        .veracrypt_binding = Some("0".repeat(64));
                    assert!(super::super::super::cleanup(&registry, &mut wrong_proof).is_err());
                    assert_eq!(fs::read(registry.path(&saved)).unwrap(), original_record);
                    assert_eq!(
                        saved
                            .freebsd_guardian
                            .as_ref()
                            .unwrap()
                            .rpc("query")
                            .unwrap()
                            .state,
                        2
                    );
                }
                if operation == "write" {
                    let mut consumer = Command::new("/bin/cat")
                        .current_dir(&active_target)
                        .uid(owner.uid)
                        .gid(owner.gid)
                        .stdin(Stdio::piped())
                        .stdout(Stdio::null())
                        .stderr(Stdio::null())
                        .spawn()
                        .unwrap();
                    assert!(super::super::super::cleanup(&registry, &mut saved).is_err());
                    assert_eq!(fs::read(registry.path(&saved)).unwrap(), original_record);
                    let busy = saved
                        .freebsd_guardian
                        .as_ref()
                        .unwrap()
                        .rpc("query")
                        .unwrap();
                    assert_eq!((busy.state, busy.flags, busy.wait_kind), (2, 0, 0));
                    drop(consumer.stdin.take());
                    assert!(consumer.wait().unwrap().success());
                } else if operation == "append" {
                    // Simulate death after saved READY but before the ordinary
                    // mount publication: recovery may adopt only this exact FSID.
                    saved.mounted = None;
                    registry.save(&saved).unwrap();
                    saved = registry
                        .records()
                        .unwrap()
                        .into_iter()
                        .find(|s| s.id == id)
                        .unwrap();
                } else {
                    // Simulate a completed native unmount whose journal update
                    // was interrupted. Live guardian drain still authorizes close.
                    exec("/sbin/umount", &[active_target.as_os_str().into()], None).unwrap();
                }
                if backend == crate::VolumeType::Veracrypt && operation == "verify" {
                    // Simulate death after proven drain and normal native outer
                    // close, before the mapped field's journal update.
                    released(&saved).unwrap();
                    super::super::super::close_mapping(&saved, saved.mapped.as_deref().unwrap())
                        .unwrap();
                    assert!(!Path::new(saved.mapped.as_deref().unwrap()).exists());
                }
                super::super::super::cleanup(&registry, &mut saved).unwrap();
                assert!(saved.initialization_directory.is_none());
                if operation == "write" {
                    assert!(!active_target.exists());
                }
                let mut status = -1;
                assert_eq!(
                    unsafe { libc::waitpid(pid as i32, &mut status, 0) },
                    pid as i32
                );
                assert_eq!(status, 0);
                assert!(
                    saved.freebsd_guardian.is_none()
                        && saved.mapped.is_none()
                        && saved.backing.is_none()
                );
                receipt["rows"][index]["phases"]
                    .as_array_mut()
                    .unwrap()
                    .push(serde_json::json!({
                    "operation": operation, "backend": backend, "initial_filesystem_uid": initial_uid,
                    "physical_device": planned.is_some(), "wrong_physical_binding_refused": planned.is_some(),
                    "recover_outer_vc_close_before_journal_update": backend == crate::VolumeType::Veracrypt && operation == "verify",
                    "mountpoint": active_target, "production_create_initialization": operation == "write",
                    "initialization_record_and_leaf_removed": operation == "write",
                    "uid": root_metadata.uid(), "gid": root_metadata.gid(), "mode": "0700",
                    "guardian_pid": pid, "guardian_owned_wait": status,
                    "persisted_lease_reloaded": true, "public_cleanup_path": true,
                    "wrong_source_binding_refused_without_mutation": true,
                    "wrong_vc_recovery_binding_refused": backend == crate::VolumeType::Veracrypt,
                    "busy_consumer_refusal_retry": operation == "write",
                    "recover_missing_mount_publication": operation == "append",
                    "recover_unmount_before_journal_update": operation == "verify",
                    "native_worker_credentials": ids, "payload": proof, "status": "passed"}));
                write_receipt(&receipt);
            }
            receipt["rows"][index]["status"] = "passed".into();
            write_receipt(&receipt);
        }
        assert!(registry.records().unwrap().is_empty());
        receipt["status"] = "passed".into();
        write_receipt(&receipt);
        println!(
            "CORE_GUARDIAN_RESULT={}",
            work.join("result.json").display()
        );
    }

    #[test]
    #[ignore = "exact retained FreeBSD core pilot02; root-controlled test ELF and saved live binding required"]
    fn recover_native_core_pilot02_by_saved_live_binding() {
        let registry = Registry::open().unwrap();
        let mut records = registry.records().unwrap();
        assert_eq!(records.len(), 1);
        let mut session = records.pop().unwrap();
        assert_eq!(session.id, "11144-1795860819789363444-0");
        assert_eq!(
            session.source,
            Path::new("/srv/lurker-fresh-20261127/core-guardian-new-fs-vUnmzy/xfs/encrypted.img")
        );
        let fixture = session
            .source
            .parent()
            .unwrap()
            .parent()
            .unwrap()
            .to_path_buf();
        println!("CORE_GUARDIAN_FIXTURE={}", fixture.display());
        super::super::super::verify_session(&session).unwrap();
        let lease = session.freebsd_guardian.as_ref().unwrap();
        assert_eq!(lease.process.as_ref().unwrap().pid, 11174);
        assert_eq!(
            lease.component_sha256,
            "096ecce6e190a5bb2c1f7dd6ddbbf2ef25f16a480efc85624634338af4bc973c"
        );
        let live = lease.rpc("query").unwrap();
        assert_eq!(
            (live.state, live.guardian_pid, live.worker_pid),
            (2, 11174, 11175)
        );
        let recorded = session.mounted.as_ref().unwrap();
        assert_eq!(recorded.target, Path::new("/tmp/lfbg-core-init-Kw17MF"));
        assert!(super::super::super::mounts()
            .unwrap()
            .iter()
            .any(|m| m == recorded));
        exec("/sbin/umount", &[recorded.target.as_os_str().into()], None).unwrap();
        lease.released().unwrap();
        let receipt_path = fixture.join("harness-recovery.json");
        let mut receipt = serde_json::json!({"status": "released-clean", "source_session": session.id,
            "guardian_pid": 11174, "worker_pid": 11175,
            "authority": "saved Registry RUNNING context and live bound native RPC; no raw discovery-file authority",
            "original_failure_preserved": true, "no_ownership_or_payload_change": true,
            "new_parent_owned_guardian_wait": false});
        let persist = |value: &serde_json::Value| {
            use std::io::Write;
            let mut file = OpenOptions::new()
                .write(true)
                .create(true)
                .truncate(true)
                .mode(0o600)
                .open(&receipt_path)
                .unwrap();
            file.write_all(&serde_json::to_vec_pretty(value).unwrap())
                .unwrap();
            file.sync_all().unwrap();
        };
        persist(&receipt);
        session.mounted = None;
        session.intended_mountpoint = None;
        registry.save(&session).unwrap();
        super::super::close(session.mapped.as_deref().unwrap()).unwrap();
        session.mapped = None;
        registry.save(&session).unwrap();
        super::super::detach_file(session.backing.as_deref().unwrap()).unwrap();
        session.backing = None;
        registry.save(&session).unwrap();
        session.freebsd_guardian.as_ref().unwrap().retire().unwrap();
        session.freebsd_guardian = None;
        registry.save(&session).unwrap();
        registry.remove(&session).unwrap();
        receipt["status"] = "closed".into();
        receipt["guardian_exit_authority"] =
            "native exact-live-guardian kqueue NOTE_EXIT exit0 and terminal ACK".into();
        persist(&receipt);
        println!("CORE_GUARDIAN_RESULT={}", receipt_path.display());
    }
}
