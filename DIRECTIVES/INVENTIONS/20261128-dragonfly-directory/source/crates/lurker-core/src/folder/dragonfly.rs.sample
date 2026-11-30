//! Native broker ownership added to the shared directory session journal.
use super::*;
use crate::new_filesystem::Owner;

const NATIVE_SCHEMA: u32 = 2;

#[derive(Clone, Debug, Serialize, Deserialize)]
pub(super) struct Lease {
    pub protocol: u32,
    pub uid: u32,
    pub gid: u32,
    pub boot: [i64; 2],
    pub state: PathBuf,
    pub underlay: Identity,
    pub fsid: Option<[i32; 2]>,
    pub normal_unmounted: bool,
}

fn invalid() -> AppError {
    AppError::new("Unverified native folder session; preserve its broker and journal.")
}

pub(super) fn boot() -> AppResult<[i64; 2]> {
    let mut value = std::mem::MaybeUninit::<libc::timespec>::uninit();
    let mut size = std::mem::size_of::<libc::timespec>();
    let mut mib = [libc::CTL_KERN, libc::KERN_BOOTTIME];
    if unsafe { libc::sysctl(mib.as_mut_ptr(), 2, value.as_mut_ptr().cast(), &mut size, std::ptr::null_mut(), 0) } != 0
        || size != std::mem::size_of::<libc::timespec>() { return Err(invalid()); }
    let value = unsafe { value.assume_init() };
    if value.tv_sec <= 0 || !(0..1_000_000_000).contains(&value.tv_nsec) { return Err(invalid()); }
    Ok([value.tv_sec, value.tv_nsec])
}

impl Lease {
    pub fn new(owner: Owner, underlay: Identity) -> AppResult<Self> {
        let value = Self { protocol: 1, uid: owner.uid, gid: owner.gid, boot: boot()?,
            state: PathBuf::from(format!("/var/run/ldf-{}-{:x}", std::process::id(), nonce())),
            underlay, fsid: None, normal_unmounted: false };
        value.validate()?;
        Ok(value)
    }

    pub fn validate(&self) -> AppResult<()> {
        let text = self.state.to_str().ok_or_else(invalid)?;
        let suffix = text.strip_prefix("/var/run/ldf-").ok_or_else(invalid)?;
        if self.protocol != 1 || self.uid == 0 || self.uid > i32::MAX as u32
            || self.gid == 0 || self.gid > i32::MAX as u32
            || self.boot[0] <= 0 || !(0..1_000_000_000).contains(&self.boot[1])
            || text.len() > 60 || suffix.is_empty()
            || !suffix.bytes().all(|b| b.is_ascii_lowercase() || b.is_ascii_digit() || b == b'-')
            || (self.normal_unmounted && self.fsid.is_none()) { return Err(invalid()); }
        Ok(())
    }

    pub fn current_boot(&self) -> AppResult<bool> { Ok(self.boot == boot()?) }
}

pub(super) fn schema(session: &Session) -> AppResult<u32> {
    match &session.dragonfly {
        Some(lease) => {
            lease.validate()?;
            if !is_folder(session.backend) || session.readonly || session.fence.is_some() { return Err(invalid()); }
            Ok(NATIVE_SCHEMA)
        }
        None => Ok(SCHEMA),
    }
}

pub(super) fn runtime() -> PathBuf { PathBuf::from("/var/run/lurker-dfly-folders") }

fn caller(login_required: bool) -> AppResult<Owner> {
    if crate::effective_uid() != 0 { return Err(AppError::new("DragonFly native FUSE requires administrator authorization.")); }
    let owner = crate::new_filesystem::invoking_owner()?;
    if login_required && (owner.uid == 0 || owner.gid == 0) {
        return Err(AppError::new("Create and mount require an authorized nonroot login account."));
    }
    Ok(owner)
}

fn package(kind: VolumeType) -> AppResult<(PathBuf, PathBuf)> {
    let engine = crate::trusted_privileged_executable(&find_program(kind)?)?;
    let directory = engine.parent().ok_or_else(invalid)?;
    let broker = crate::trusted_privileged_executable(&directory.join(format!("{}-broker", program_name(kind)?)))?;
    let manifest = crate::trust::trusted_runtime_file(&directory.join(format!("{}-dragonfly.json", kind.as_str())), 65536)?;
    let value: serde_json::Value = serde_json::from_slice(&manifest).map_err(|_| invalid())?;
    if value["protocol"] != 1 || value["backend"] != kind.as_str()
        || value["engine"].as_str() != engine.to_str() || value["broker"].as_str() != broker.to_str()
        || value["caller_access"] != true || value["durable_close"] != true {
        return Err(AppError::new("Install the complete identified DragonFly folder package before supplying credentials."));
    }
    Ok((engine, broker))
}

fn reserve_target(path: &Path, owner: Owner) -> AppResult<PathBuf> {
    match fs::symlink_metadata(path) {
        Ok(metadata) if metadata.is_dir() => return fs::canonicalize(path).map_err(|e| AppError::io("Resolve mount target", e)),
        Ok(_) => return Err(AppError::new("Mount target must be a directory.")),
        Err(error) if error.kind() == std::io::ErrorKind::NotFound => (),
        Err(error) => return Err(AppError::io("Inspect mount target", error)),
    }
    let parent = fs::canonicalize(path.parent().filter(|p| !p.as_os_str().is_empty()).unwrap_or(Path::new(".")))
        .map_err(|e| AppError::io("Resolve mount target parent", e))?;
    let name = path.file_name().ok_or_else(invalid)?;
    let held = OpenOptions::new().read(true).custom_flags(libc::O_DIRECTORY | libc::O_NOFOLLOW).open(&parent)
        .map_err(|e| AppError::io("Hold mount target parent", e))?;
    let bytes = dragonfly_user::files(owner, &["reserve".into(), held.as_raw_fd().to_string().into(), name.into(), parent.as_os_str().into()], &[&held])?;
    let expected: Identity = serde_json::from_slice(&bytes).map_err(|_| invalid())?;
    let target = parent.join(name);
    if Identity::read(&target)? != expected { return Err(AppError::new("Mount target parent changed; retain the caller-created directory.")); }
    Ok(target)
}

fn startup_events(path: &Path) -> AppResult<Vec<serde_json::Value>> {
    let file = OpenOptions::new().read(true).custom_flags(libc::O_NOFOLLOW | libc::O_NONBLOCK).open(path)
        .map_err(|e| AppError::io("Read native startup receipt", e))?;
    if private_record_metadata(&file)?.len() > 65536 { return Err(invalid()); }
    let mut bytes = Vec::new();
    file.take(65537).read_to_end(&mut bytes).map_err(|e| AppError::io("Read native startup receipt", e))?;
    if bytes.len() > 65536 { return Err(invalid()); }
    bytes.split_inclusive(|byte| *byte == b'\n').filter(|line| line.ends_with(b"\n"))
        .map(|line| serde_json::from_slice(line).map_err(|_| invalid())).collect()
}

pub(super) fn mount(runtime: &Runtime, mut command: MountCommand, output: Output, initializing: bool, initial_source: Option<&Path>) -> AppResult<PathBuf> {
    let owner = caller(true)?;
    if command.privilege_mode != PrivilegeMode::Privileged || command.keyfile.is_some()
        || command.readonly || !command.peer_sources.is_empty() || command.allow_degraded { return Err(invalid()); }
    if command.volume_type == VolumeType::Auto { command.volume_type = detect_type(&command.source)?; }
    if !is_folder(command.volume_type) { return Err(invalid()); }
    let (engine, broker) = package(command.volume_type)?;
    let source = fs::canonicalize(&command.source).map_err(|e| AppError::io("Resolve encrypted directory", e))?;
    if !source.is_dir() || (!initializing && detect_type(&source)? != command.volume_type) { return Err(invalid()); }
    let source_identity = Identity::read(&source)?;
    let target = reserve_target(&command.mountpoint, owner)?;
    if source.starts_with(&target) || target.starts_with(&source) { return Err(AppError::new("Vault and mountpoint must not contain one another.")); }
    for (_, session) in runtime.sessions()? {
        let lease = session.dragonfly.as_ref().ok_or_else(invalid)?;
        if session.source_identity == source_identity || session.source == source || session.mountpoint == target {
            return Err(AppError::new(if lease.current_boot()? { "Vault or target has a retained session; close it before reuse." }
                else { "A previous-boot journal needs explicit reconciliation; preserve it." }));
        }
    }
    let local_state = if command.volume_type != VolumeType::Gocryptfs { Some(dragonfly_user::local_state(owner, command.volume_type)?) } else { None };
    let secret = password(command.passphrase, false)?;
    let directory = runtime.path.join(format!("session-{}-{}", std::process::id(), nonce()));
    secure_dir(&directory)?;
    let lease = Lease::new(owner, Identity::read(&target)?)?;
    let mut session = Session { schema: NATIVE_SCHEMA, backend: command.volume_type, source, source_identity,
        mountpoint: target, readonly: false, mount_identity: None, mounted_directory: None,
        process: None, supervisor: None, fence: None, dragonfly: Some(lease) };
    save(&directory, &session)?;
    let events = directory.join("broker-events.jsonl");
    let log = OpenOptions::new().write(true).create_new(true).mode(0o600).custom_flags(libc::O_NOFOLLOW).open(&events)
        .map_err(|e| AppError::io("Create protected native event log", e))?;
    let mut launch = Command::new(broker);
    launch.env_clear().env("PATH", "/usr/bin:/bin").env("SUDO_UID", owner.uid.to_string()).env("SUDO_GID", owner.gid.to_string())
        .arg(&session.source).arg(&session.dragonfly.as_ref().unwrap().state).arg(&engine);
    if let Some(path) = local_state { launch.arg(path); }
    if let Some(path) = initial_source {
        if !initializing || command.volume_type != VolumeType::Cryfs { return Err(invalid()); }
        launch.env("LURKER_CRYFS_INITIAL_SOURCE", path);
    }
    launch.arg(&session.mountpoint).stdin(Stdio::piped())
        .stdout(Stdio::from(log.try_clone().map_err(|e| AppError::io("Hold native event log", e))?))
        .stderr(Stdio::from(log));
    unsafe { launch.pre_exec(|| { if libc::setsid() < 0 { Err(std::io::Error::last_os_error()) } else { Ok(()) } }); }
    let mut child = launch.spawn().map_err(|e| AppError::io("Start native folder broker", e))?;
    session.supervisor = process_snapshot(child.id())?;
    save(&directory, &session)?;
    if session.supervisor.is_none() { return Err(invalid()); }
    send(&mut child, &secret)?;
    drop(child.stdin.take());
    let started = Instant::now();
    loop {
        for event in startup_events(&events)? {
            match event["event"].as_str() {
                Some("worker") => {
                    let pid = event["pid"].as_u64().and_then(|n| u32::try_from(n).ok()).filter(|n| *n > 0).ok_or_else(invalid)?;
                    let sec = event["birth_sec"].as_i64().filter(|n| *n > 0).ok_or_else(invalid)?;
                    let usec = event["birth_usec"].as_i64().filter(|n| (0..1_000_000).contains(n)).ok_or_else(invalid)?;
                    if event["source_dev"].as_u64() != Some(session.source_identity.device)
                        || event["source_ino"].as_u64() != Some(session.source_identity.inode) { return Err(invalid()); }
                    let process = Process { pid, birth: format!("{sec}:{usec}") };
                    if session.process.as_ref().is_some_and(|old| old.pid != process.pid || old.birth != process.birth) { return Err(invalid()); }
                    if session.process.is_none() {
                        session.process = Some(process);
                        save(&directory, &session)?;
                    }
                }
                Some("mounted") => {
                    let process = session.process.as_ref().ok_or_else(invalid)?;
                    if event["pid"].as_u64() != Some(process.pid as u64) || !alive(process)? { return Err(invalid()); }
                    let fsid = [event["fsid0"].as_i64(), event["fsid1"].as_i64()];
                    session.dragonfly.as_mut().unwrap().fsid = Some([
                        fsid[0].and_then(|n| i32::try_from(n).ok()).ok_or_else(invalid)?,
                        fsid[1].and_then(|n| i32::try_from(n).ok()).ok_or_else(invalid)?]);
                    session.mount_identity = crate::bsd::folder_mount_identity(&session.mountpoint)?;
                    if session.mount_identity.is_none() { return Err(invalid()); }
                    session.mounted_directory = Some(Identity::read(&session.mountpoint)?);
                    save(&directory, &session)?;
                    output.success(&format!("Mounted {} at {}", session.backend, session.mountpoint.display()));
                    return Ok(directory);
                }
                Some(name) if name.contains("unconfirmed") || name.contains("unknown") || name.ends_with("failed_retained") => {
                    save(&directory, &session)?;
                    return Err(AppError::new(format!("Native startup retained its session at {}.", directory.display())));
                }
                _ => (),
            }
        }
        if child.try_wait().map_err(|e| AppError::io("Observe native broker", e))?.is_some()
            || started.elapsed() > Duration::from_secs(240) { return Err(AppError::new(format!("Native startup unconfirmed; retain {}.", directory.display()))); }
        std::thread::sleep(Duration::from_millis(50));
    }
}

pub(super) fn close_directory(directory: &Path, mut session: Session, output: Output) -> AppResult<()> {
    let owner = caller(false)?;
    let lease = session.dragonfly.as_mut().ok_or_else(invalid)?;
    lease.validate()?;
    if (owner.uid != 0 && owner.uid != lease.uid) || !lease.current_boot()? { return Err(invalid()); }
    let worker = session.process.as_ref().ok_or_else(invalid)?;
    let fsid = lease.fsid.ok_or_else(invalid)?;
    // Reconnect or read a positive terminal receipt from the original broker.
    // No native detach, PID signal or missing-process fallback is permitted.
    let observation = dragonfly_broker::close(&lease.state, lease.uid, worker, &session.source_identity, fsid, lease.normal_unmounted)?;
    lease.normal_unmounted |= observation.normal_unmount;
    save(directory, &session)?;
    if !observation.closed { return Err(AppError::new(observation.error.unwrap_or_else(|| "Native close retained its session.".into()))); }
    let parent = directory.parent().ok_or_else(invalid)?;
    let name = directory.file_name().ok_or_else(invalid)?.to_string_lossy();
    fs::rename(directory, parent.join(format!("closed-{name}"))).map_err(|e| AppError::io("Archive positively closed folder journal", e))?;
    sync_dir(parent)?;
    output.success("Directory vault closed.");
    Ok(())
}

fn owned_staging(parent: &Path, name: &str, owner: Owner) -> AppResult<File> {
    let path = parent.join(name);
    fs::DirBuilder::new().mode(0o700).create(&path).map_err(|e| AppError::io("Reserve new private initialization directory", e))?;
    let file = OpenOptions::new().read(true).custom_flags(libc::O_DIRECTORY | libc::O_NOFOLLOW).open(path)
        .map_err(|e| AppError::io("Hold new initialization directory", e))?;
    if file.metadata().map_err(|e| AppError::io("Inspect new initialization directory", e))?.uid() != 0
        || unsafe { libc::fchown(file.as_raw_fd(), owner.uid, owner.gid) } != 0 {
        return Err(AppError::new("Cannot assign the newly reserved initialization directory."));
    }
    file.sync_all().map_err(|e| AppError::io("Sync new initialization ownership", e))?;
    Ok(file)
}

fn receipt(directory: &Path, name: &str, value: serde_json::Value) -> AppResult<()> {
    let bytes = serde_json::to_vec(&value).map_err(|_| invalid())?;
    let mut file = OpenOptions::new().write(true).create_new(true).mode(0o600).custom_flags(libc::O_NOFOLLOW)
        .open(directory.join(name)).map_err(|e| AppError::io("Reserve private create receipt", e))?;
    file.write_all(&bytes).and_then(|_| file.sync_all()).map_err(|e| AppError::io("Sync private create receipt", e))?;
    sync_dir(directory)
}

pub(super) fn create(runtime: &Runtime, command: CreateCommand, output: Output) -> AppResult<()> {
    use std::os::unix::fs::PermissionsExt;
    let owner = caller(true)?;
    if command.privilege_mode != PrivilegeMode::Privileged || !is_folder(command.volume_type) { return Err(invalid()); }
    validate_create_options(&command)?;
    let (engine, _) = package(command.volume_type)?;
    let parent = fs::canonicalize(command.target.parent().filter(|p| !p.as_os_str().is_empty()).unwrap_or(Path::new(".")))
        .map_err(|e| AppError::io("Resolve new vault parent", e))?;
    let name = command.target.file_name().ok_or_else(invalid)?;
    let target = parent.join(name);
    let held_parent = OpenOptions::new().read(true).custom_flags(libc::O_DIRECTORY | libc::O_NOFOLLOW).open(&parent)
        .map_err(|e| AppError::io("Hold new vault parent", e))?;
    dragonfly_user::files(owner, &["probe".into(), held_parent.as_raw_fd().to_string().into(), name.into(), parent.as_os_str().into()], &[&held_parent])?;
    let secret = password(command.passphrase, true)?;
    let id = format!("{}-{:x}", std::process::id(), nonce());
    let journal = runtime.path.join(format!("create-{id}"));
    secure_dir(&journal)?;
    let staging = PathBuf::from(format!("/var/run/ldf-init-{id}"));
    fs::DirBuilder::new().mode(0o700).create(&staging).map_err(|e| AppError::io("Reserve root-controlled initialization parent", e))?;
    let parent_handle = OpenOptions::new().read(true).custom_flags(libc::O_DIRECTORY | libc::O_NOFOLLOW).open(&staging)
        .map_err(|e| AppError::io("Hold initialization parent", e))?;
    let source = staging.join("vault");
    let source_handle = owned_staging(&staging, "vault", owner)?;
    let _target_handle = owned_staging(&staging, "mount", owner)?;
    receipt(&journal, "initialization.json", serde_json::json!({"protocol":1,"uid":owner.uid,"gid":owner.gid,
        "backend":command.volume_type,"target":target,"staging":staging,"source_identity":Identity::read(&source)?}))?;
    // The caller must be able to traverse the actual stage, including for the
    // broker's independently dropped-credential access probe. Its children are
    // private caller directories; the parent cannot be renamed by that caller.
    parent_handle.set_permissions(fs::Permissions::from_mode(0o711)).map_err(|e| AppError::io("Enable caller traversal of private initialization", e))?;
    parent_handle.sync_all().map_err(|e| AppError::io("Sync initialization parent", e))?;
    if command.volume_type == VolumeType::Cryfs {
        let directory = mount(runtime, MountCommand { privilege_mode: PrivilegeMode::Privileged,
            source: source.clone(), mountpoint: staging.join("mount"), volume_type: VolumeType::Cryfs,
            passphrase: Some(secret), keyfile: None, tag: None, readonly: false,
            peer_sources: Vec::new(), allow_degraded: false }, Output::silent(), true, Some(&target))?;
        let session = runtime.sessions()?.into_iter().find(|(path, _)| path == &directory).ok_or_else(invalid)?.1;
        close_directory(&directory, session, Output::silent())?;
    } else {
        dragonfly_user::initialize(owner, command.volume_type, &engine, &source, &secret)?;
    }
    let config = match command.volume_type {
        VolumeType::Gocryptfs => "gocryptfs.conf",
        VolumeType::Cryfs => "cryfs.config",
        VolumeType::Cryptomator => "vault.cryptomator",
        _ => return Err(invalid()),
    };
    let published = dragonfly_user::files(owner, &["publish".into(), source_handle.as_raw_fd().to_string().into(),
        held_parent.as_raw_fd().to_string().into(), name.into(), config.into(), source.as_os_str().into(), parent.as_os_str().into()],
        &[&source_handle, &held_parent])?;
    let identity: Identity = serde_json::from_slice(&published).map_err(|_| invalid())?;
    if Identity::read(&target)? != identity { return Err(AppError::new("Vault parent changed; preserve both private initialization and published ciphertext.")); }
    receipt(&journal, "published.json", serde_json::json!({"target":target,"identity":identity}))?;
    let cleaned = dragonfly_user::files(owner, &["clean".into(), source_handle.as_raw_fd().to_string().into(), source.as_os_str().into()], &[&source_handle])?;
    if serde_json::from_slice::<serde_json::Value>(&cleaned).map_err(|_| invalid())? != serde_json::json!({"cleaned":true}) { return Err(invalid()); }
    fs::remove_dir(&source).and_then(|_| fs::remove_dir(staging.join("mount"))).and_then(|_| fs::remove_dir(&staging))
        .map_err(|e| AppError::io("Remove empty owned initialization directories", e))?;
    receipt(&journal, "completed.json", serde_json::json!({"published":true,"caller_cleaned_initialization":true,"staging_removed":true}))?;
    output.success(&format!("Created {} directory at {}", command.volume_type, target.display()));
    Ok(())
}

fn matches(session: &Session, target: &Path, source_only: bool) -> bool {
    session.source == target || (!source_only && session.mountpoint == target)
}

pub(super) fn owns_target(target: &Path) -> AppResult<bool> {
    let owner = caller(false)?;
    Ok(session_snapshot(&runtime())?.iter().any(|(_, s)| s.dragonfly.as_ref().is_some_and(|lease|
        (owner.uid == 0 || owner.uid == lease.uid) && matches(s, target, false))))
}

pub(super) fn unmount(runtime: &Runtime, command: UnmountCommand, output: Output, source_only: bool) -> AppResult<()> {
    let owner = caller(false)?;
    if command.privilege_mode != PrivilegeMode::Privileged { return Err(invalid()); }
    let sessions = runtime.sessions()?;
    let allowed = |session: &Session| session.dragonfly.as_ref().is_some_and(|lease| owner.uid == 0 || owner.uid == lease.uid)
        && (command.volume_type == VolumeType::Auto || command.volume_type == session.backend);
    // Prefer the journal's exact spelling. A renamed mount ancestor must not
    // redirect close toward a replacement or require resolving its old path.
    let mut found: Vec<_> = sessions.iter().filter(|(_, session)| allowed(session) && matches(session, &command.target, source_only)).collect();
    if found.is_empty() {
        let canonical = fs::canonicalize(&command.target).map_err(|e| AppError::io("Resolve vault session alias", e))?;
        found = sessions.iter().filter(|(_, session)| allowed(session) && matches(session, &canonical, source_only)).collect();
    }
    if found.len() != 1 { return Err(AppError::new("Select exactly one owned native directory session.")); }
    let (directory, session) = found[0];
    close_directory(directory, session.clone(), output)
}

pub(super) fn list() -> AppResult<Vec<ActiveVolume>> {
    if crate::effective_uid() != 0 { return Ok(Vec::new()); }
    let owner = caller(false)?;
    let mut result = Vec::new();
    for (directory, session) in session_snapshot(&runtime())? {
        let lease = session.dragonfly.as_ref().ok_or_else(invalid)?;
        if owner.uid != 0 && lease.uid != owner.uid { continue; }
        // Unknown/failed sessions remain visible until positively reconciled.
        result.push(ActiveVolume { privilege_mode: PrivilegeMode::Privileged, source_path: Some(session.source),
            readonly: false, mapper_name: format!("{}:{}", session.backend, directory.file_name().unwrap().to_string_lossy()),
            mapper_path: directory, mountpoint: Some(session.mountpoint), filesystem_type: Some(session.backend.to_string()) });
    }
    Ok(result)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn native_lease_binds_boot_owner_state_and_unmount_phase() {
        assert_eq!(boot().unwrap(), boot().unwrap());
        let mut lease = Lease::new(Owner { uid: 1300, gid: 1300 }, Identity { device: 1, inode: 2 }).unwrap();
        assert!(lease.current_boot().unwrap());
        lease.normal_unmounted = true;
        assert!(lease.validate().is_err());
        lease.fsid = Some([1, 2]);
        assert!(lease.validate().is_ok());
        lease.uid = 0;
        assert!(lease.validate().is_err());
        lease.uid = 1300;
        for path in ["/tmp/ldf-other", "/var/run/ldf-", "/var/run/ldf-a/../other"] {
            lease.state = path.into();
            assert!(lease.validate().is_err());
        }
    }
}
