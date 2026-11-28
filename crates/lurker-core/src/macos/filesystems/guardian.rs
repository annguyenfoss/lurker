//! Login-user integration of the separately installed native guardian v2.
//! The native caller authenticates peers/nonces and proves terminal exit with
//! kqueue. A saved frame supplies identity only, never storage-release authority.
use super::*;

const PREFIX: &str = "/usr/local/libexec/lurker-filesystems/native-guardian-v2";

#[derive(Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub(super) struct Lease {
    driver: PathBuf,
    sha256: String,
    underlay: [u64; 2],
    binding: Option<Vec<u8>>,
    crypto_closed: bool,
}

fn refused() -> AppError {
    AppError::new(
        "Native filesystem guardian identity or completion is unproven; preserving the encrypted provider and recovery session.",
    )
}

fn digest(path: &Path) -> AppResult<String> {
    let result = checked(
        Path::new("/usr/bin/shasum"),
        &[
            "-a".into(),
            "256".into(),
            "--".into(),
            path.as_os_str().into(),
        ],
        None,
    )?;
    let text = String::from_utf8_lossy(&result.stdout);
    let value = text.split_whitespace().next().ok_or_else(refused)?;
    if value.len() != 64 || !value.bytes().all(|byte| byte.is_ascii_hexdigit()) {
        return Err(refused());
    }
    Ok(value.to_ascii_lowercase())
}

pub(super) fn available() -> AppResult<PathBuf> {
    if crate::effective_uid() == 0 {
        return Err(AppError::new(
            "Native filesystem guardians must run as the login user.",
        ));
    }
    let driver = crate::trust::trusted_privileged_executable(
        &Path::new(PREFIX).join("lklfuse-macfuse"),
    ).map_err(|error| AppError::new(format!(
        "Install the administrator-controlled host-native guardian v2 prerequisite separately: {}", error.message
    )))?;
    let output = checked(&driver, &args(&["--lurker-capabilities"]), None)?;
    let caps: serde_json::Value = serde_json::from_slice(&output.stdout).map_err(|_| refused())?;
    if caps["macos_guardian_protocol"].as_u64() != Some(2)
        || [
            "caller_protocol",
            "fresh_root_protocol",
            "terminal_exit_protocol",
        ]
        .iter()
        .any(|key| caps[*key].as_u64() != Some(1))
        || caps["regular_source"].as_bool() != Some(true)
        || caps["mapped_source"].as_bool() != Some(false)
    {
        return Err(refused());
    }
    for name in ["mkfs.xfs", "mkntfs", "ntfs2btrfs"] {
        let tool = crate::trust::trusted_privileged_executable(&Path::new(PREFIX).join(name))?;
        if tool.parent() != driver.parent() {
            return Err(refused());
        }
    }
    Ok(driver)
}

fn u64_at(bytes: &[u8], offset: usize) -> u64 {
    u64::from_be_bytes(bytes[offset..offset + 8].try_into().unwrap())
}
fn u32_at(bytes: &[u8], offset: usize) -> u32 {
    u32::from_be_bytes(bytes[offset..offset + 4].try_into().unwrap())
}
fn state(bytes: &[u8]) -> u16 {
    u16::from_be_bytes(bytes[12..14].try_into().unwrap())
}
fn clean(bytes: &[u8], expected_state: u16) -> bool {
    state(bytes) == expected_state
        && u32_at(bytes, 16) == 127
        && u64_at(bytes, 24) == 1023
        && u64_at(bytes, 32) == 1023
        && u32_at(bytes, 20) == 0
        && u32_at(bytes, 296) == 0
        && u32_at(bytes, 300) == 0
        && u32_at(bytes, 280) == 1
        && u32_at(bytes, 284) == 0
}

fn rpc(path: &Path, session: &mut Session, action: &str) -> AppResult<Vec<u8>> {
    let lease = session.guardian.as_ref().ok_or_else(refused)?;
    let driver = crate::trust::trusted_privileged_executable(&lease.driver)?;
    if driver != lease.driver || digest(&driver)? != lease.sha256 {
        return Err(refused());
    }
    let result = checked(
        &driver,
        &[
            "--guardian-rpc-v2".into(),
            path.as_os_str().into(),
            action.into(),
        ],
        None,
    )?;
    let frame = result.stdout;
    // The native caller already applies the full v2 codec, live peer/birth,
    // current boot, component SHA and fresh nonce checks. Correlate that live
    // reply with this core-owned provider, status inode and mount underlay.
    if frame.len() != 512
        || &frame[..8] != b"LFG2\0\x02\0\x20"
        || u32_at(&frame, 8) != 512
        || frame[14..16] != [0, 0]
        || frame[312..].iter().any(|byte| *byte != 0)
    {
        return Err(refused());
    }
    let status = fs::symlink_metadata(path.join("status"))
        .map_err(|error| AppError::io("Inspect guardian status identity", error))?;
    let hash = frame[248..280]
        .iter()
        .map(|byte| format!("{byte:02x}"))
        .collect::<String>();
    if hash != lease.sha256
        || u64_at(&frame, 104) != u64::from(crate::effective_uid())
        || u64_at(&frame, 160) != status.dev()
        || u64_at(&frame, 168) != status.ino()
        || u64_at(&frame, 176) != session.image_dev
        || u64_at(&frame, 184) != session.image_ino
        || u32_at(&frame, 208) != 1
        || u64_at(&frame, 200) != 0
        || u32_at(&frame, 212)
            != if session.kind == Kind::NativeGuardianXfs {
                2
            } else {
                3
            }
        || [u64_at(&frame, 232), u64_at(&frame, 240)] != lease.underlay
        || (session.pid != 0 && u64_at(&frame, 112) != u64::from(session.pid))
    {
        return Err(refused());
    }
    if let Some(expected) = &lease.binding {
        if expected.len() != 512
            || frame[40..72] != expected[40..72]
            || frame[88..216] != expected[88..216]
            || frame[248..280] != expected[248..280]
            || (state(expected) >= 2 && frame[216..248] != expected[216..248])
        {
            return Err(refused());
        }
    }
    if !lease.crypto_closed {
        let image = fs::symlink_metadata(&session.image)
            .map_err(|error| AppError::io("Inspect guardian source geometry", error))?;
        if image.len() != u64_at(&frame, 192) {
            return Err(refused());
        }
    }
    if u32_at(&frame, 20) != 0 || u32_at(&frame, 300) != 0 || state(&frame) == 5 {
        return Err(AppError::new(format!(
            "Native guardian retained storage error {} at stage {}; provider remains owned.",
            u32_at(&frame, 300),
            u32_at(&frame, 296)
        )));
    }
    // Adopt STARTING and then READY identities only from this live exchange.
    if lease.binding.as_ref().is_none_or(|old| state(old) == 1) {
        session.guardian.as_mut().unwrap().binding = Some(frame.clone());
        save(path, session)?;
    }
    Ok(frame)
}

fn remember_mount(path: &Path, session: &mut Session, frame: &[u8]) -> AppResult<()> {
    if state(frame) != 2 || !session.kind.native_guardian() {
        return Err(refused());
    }
    let identity = mount_identity(&session.mountpoint)?.ok_or_else(refused)?;
    if !identity.starts_with(&format!(
        "native-lkl-{} on {} (macfuse,",
        session.kind.name(),
        session.mountpoint.display()
    )) || mount_is_readonly(&session.mountpoint)?
    {
        return Err(refused());
    }
    let point = CString::new(session.mountpoint.as_os_str().as_bytes()).map_err(|_| refused())?;
    let mut native = std::mem::MaybeUninit::<libc::statfs>::uninit();
    // SAFETY: point is NUL terminated and native points to writable storage.
    if unsafe { libc::statfs(point.as_ptr(), native.as_mut_ptr()) } != 0 {
        return Err(AppError::io(
            "Inspect native guardian FSID",
            std::io::Error::last_os_error(),
        ));
    }
    // SAFETY: successful statfs initialized the structure.
    let native = unsafe { native.assume_init() };
    // SAFETY: Darwin fsid_t is two native-endian int32 words. libc keeps its
    // members private; transmute checks the ABI size at compile time.
    let fsid: [i32; 2] = unsafe { std::mem::transmute(native.f_fsid) };
    if [fsid[0] as u32 as u64, fsid[1] as u32 as u64] != [u64_at(frame, 216), u64_at(frame, 224)] {
        return Err(refused());
    }
    if session
        .mount_identity
        .as_ref()
        .is_some_and(|old| old != &identity)
    {
        return Err(refused());
    }
    session.mount_identity = Some(identity);
    session.mount_dev = Some(
        fs::metadata(&session.mountpoint)
            .map_err(|error| AppError::io("Inspect native mount", error))?
            .dev(),
    );
    save(path, session)
}

pub(super) fn start(
    registry: &Registry,
    source: &Path,
    point: &Path,
    image: &Path,
    kind: Kind,
    readonly: bool,
    initialize: bool,
) -> AppResult<bool> {
    if readonly {
        return Err(AppError::new(
            "The native guardian route currently admits writable regular-file providers only; a read-only request cannot fall back to a VM or writable mount.",
        ));
    }
    let driver = available()?;
    let underlay = fs::symlink_metadata(point)
        .map_err(|error| AppError::io("Inspect native mount underlay", error))?;
    if !underlay.is_dir()
        || underlay.uid() != crate::effective_uid()
        || underlay.mode() & 0o077 != 0
    {
        return Err(refused());
    }
    let (path, mut session) =
        reserve_session(registry, source, point, image, kind, false, None, false)?;
    session.guardian = Some(Lease {
        sha256: digest(&driver)?,
        driver: driver.clone(),
        underlay: [underlay.dev(), underlay.ino()],
        binding: None,
        crypto_closed: false,
    });
    save(&path, &session)?;
    let log = OpenOptions::new()
        .write(true)
        .create_new(true)
        .mode(0o600)
        .custom_flags(libc::O_NOFOLLOW | libc::O_CLOEXEC)
        .open(path.join("driver.log"))
        .map_err(|error| AppError::io("Create native guardian log", error))?;
    let mut command = Command::new(&driver);
    command.args([
        OsString::from("--guardian-v2"),
        image.as_os_str().into(),
        point.as_os_str().into(),
        kind.name().into(),
        path.as_os_str().into(),
    ]);
    if initialize {
        command.arg("--initialize-new-root");
    }
    command
        .env("LC_ALL", "C")
        .env_remove("DYLD_INSERT_LIBRARIES")
        .stdin(Stdio::null())
        .stdout(Stdio::from(log.try_clone().map_err(|error| {
            AppError::io("Clone native guardian log", error)
        })?))
        .stderr(Stdio::from(log));
    // SAFETY: the child hook calls only the async-signal-safe setsid syscall.
    unsafe {
        command.pre_exec(|| {
            if libc::setsid() < 0 {
                Err(std::io::Error::last_os_error())
            } else {
                Ok(())
            }
        });
    }
    let mut child = command
        .spawn()
        .map_err(|error| AppError::io("Start native guardian", error))?;
    session.pid = child.id();
    save(&path, &session)?;
    let deadline = Instant::now() + Duration::from_secs(35);
    loop {
        if path
            .join("status")
            .metadata()
            .is_ok_and(|metadata| metadata.len() == 512)
        {
            let frame = rpc(&path, &mut session, "query")?;
            if state(&frame) == 2 {
                remember_mount(&path, &mut session, &frame)?;
                return Ok(true);
            }
        }
        if child
            .try_wait()
            .map_err(|error| AppError::io("Wait for native guardian startup", error))?
            .is_some()
            || Instant::now() >= deadline
        {
            return Err(refused());
        }
        thread::sleep(Duration::from_millis(100));
    }
}

pub(super) fn close(path: &Path, session: &mut Session) -> AppResult<()> {
    let source = fs::metadata(&session.source)
        .map_err(|error| AppError::io("Inspect guardian encrypted source", error))?;
    if source.dev() != session.source_dev || source.ino() != session.source_ino || session.apple {
        return Err(refused());
    }
    let crypto_present = read_veracrypt_volumes(false)?
        .iter()
        .any(|volume| same_path(&volume.source, &session.source));
    let already_closed = session.guardian.as_ref().ok_or_else(refused)?.crypto_closed;
    if crypto_present {
        if already_closed {
            return Err(refused());
        }
        validate_image(session)?;
    } else {
        // An interrupted caller may have normally detached crypto after an
        // authenticated release. A NEW live release is still mandatory below.
        if session.image.exists() {
            return Err(refused());
        }
        session.guardian.as_mut().unwrap().crypto_closed = true;
    }
    let mut frame = rpc(path, session, "query")?;
    if state(&frame) == 2 {
        if !crypto_present {
            return Err(refused());
        }
        if mount_identity(&session.mountpoint)?.is_some() {
            remember_mount(path, session, &frame)?;
            validate_session_mount(session)?;
            checked(
                Path::new("/sbin/umount"),
                &[session.mountpoint.as_os_str().into()],
                None,
            )?;
        }
    }
    let deadline = Instant::now() + Duration::from_secs(125);
    while !clean(&frame, 6) {
        if Instant::now() >= deadline {
            return Err(refused());
        }
        frame = rpc(path, session, "close")?;
        if !clean(&frame, 6) {
            thread::sleep(Duration::from_millis(100));
        }
    }
    if mount_identity(&session.mountpoint)?.is_some() {
        return Err(refused());
    }
    if crypto_present {
        validate_image(session)?;
        close_session_crypto(session)?;
        if read_veracrypt_volumes(false)?
            .iter()
            .any(|volume| same_path(&volume.source, &session.source))
            || session.image.exists()
        {
            return Err(refused());
        }
    }
    session.guardian.as_mut().unwrap().crypto_closed = true;
    save(path, session)?;
    let terminal = rpc(path, session, "retire")?;
    if !clean(&terminal, 7) {
        return Err(refused());
    }
    fs::remove_dir_all(path)
        .map_err(|error| AppError::io("Remove normally retired guardian session", error))
}

pub(super) fn format(
    source: &Path,
    pass: &[u8],
    keyfile: Option<&Path>,
    kind: Kind,
) -> AppResult<()> {
    let driver = available()?;
    let tools = driver.parent().ok_or_else(refused)?;
    let registry = Registry::lock()?;
    let opened = open_image(source, pass, false, keyfile, true)?;
    let parent = source.parent().ok_or_else(refused)?;
    let blank = parent.join("new-native-filesystem.raw");
    let point = parent.join("native-initialize");
    let result = (|| {
        fs::DirBuilder::new()
            .mode(0o700)
            .create(&point)
            .map_err(|error| AppError::io("Reserve native initialization mount", error))?;
        let initial = fs::symlink_metadata(&opened.path)
            .map_err(|error| AppError::io("Inspect new decrypted provider", error))?;
        let size = initial.len();
        if size % 512 != 0 || size < 512 * 1024 * 1024 {
            return Err(refused());
        }
        if kind == Kind::NativeGuardianXfs {
            checked(
                &tools.join("mkfs.xfs"),
                &args(&[
                    "-b",
                    "size=4096",
                    "-s",
                    "size=512",
                    "-i",
                    "size=512,sparse=0,nrext64=0",
                    "-m",
                    "crc=1,finobt=1,rmapbt=0,reflink=0,inobtcount=0,bigtime=0,metadir=0",
                    "-n",
                    "ftype=1",
                    "-d",
                    &format!("file=1,name={},size={size}", blank.display()),
                ]),
                None,
            )?;
        } else {
            OpenOptions::new()
                .write(true)
                .create_new(true)
                .mode(0o600)
                .custom_flags(libc::O_NOFOLLOW | libc::O_CLOEXEC)
                .open(&blank)
                .and_then(|file| file.set_len(size))
                .map_err(|error| AppError::io("Reserve blank native Btrfs image", error))?;
            checked(
                &tools.join("mkntfs"),
                &[
                    "-F".into(),
                    "-Q".into(),
                    "-s".into(),
                    "512".into(),
                    "-c".into(),
                    "4096".into(),
                    blank.as_os_str().into(),
                ],
                None,
            )?;
            let metadata = fs::symlink_metadata(&blank)
                .map_err(|error| AppError::io("Inspect blank Btrfs conversion input", error))?;
            checked(
                &tools.join("ntfs2btrfs"),
                &[
                    format!(
                        "--fresh-format={}:{}:{}",
                        metadata.dev(),
                        metadata.ino(),
                        size
                    )
                    .into(),
                    "--hash=crc32c".into(),
                    "--compress=none".into(),
                    blank.as_os_str().into(),
                ],
                None,
            )?;
        }
        // Blank filesystem metadata only: never import existing plaintext.
        let mut input = OpenOptions::new()
            .read(true)
            .custom_flags(libc::O_NOFOLLOW)
            .open(&blank)
            .map_err(|error| AppError::io("Open blank native filesystem", error))?;
        let mut image = OpenOptions::new()
            .read(true)
            .write(true)
            .custom_flags(libc::O_NOFOLLOW)
            .open(&opened.path)
            .map_err(|error| AppError::io("Open new native decrypted provider", error))?;
        let metadata = image
            .metadata()
            .map_err(|error| AppError::io("Inspect new native provider", error))?;
        if (metadata.dev(), metadata.ino(), metadata.len()) != (initial.dev(), initial.ino(), size)
            || input
                .metadata()
                .map_err(|error| AppError::io("Inspect blank native filesystem", error))?
                .len()
                != size
            || std::io::copy(&mut input, &mut image)
                .map_err(|error| AppError::io("Initialize encrypted native filesystem", error))?
                != size
        {
            return Err(refused());
        }
        image
            .sync_all()
            .map_err(|error| AppError::io("Sync new native provider", error))?;
        drop(image);
        start(&registry, source, &point, &opened.path, kind, false, true)?;
        let (path, mut session) = registry
            .sessions()?
            .into_iter()
            .find(|(_, session)| same_path(&session.source, source))
            .ok_or_else(refused)?;
        close(&path, &mut session)
    })();
    if result.is_err() {
        if !registry
            .sessions()?
            .iter()
            .any(|(_, session)| same_path(&session.source, source))
        {
            close_identified_crypto(source, &opened.path)?;
        }
        return result;
    }
    fs::remove_file(&blank)
        .and_then(|_| fs::remove_dir(&point))
        .map_err(|error| AppError::io("Remove blank native initialization artifacts", error))
}
