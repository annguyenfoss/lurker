use super::*;

#[derive(Serialize, Deserialize)]
struct CloseResult {
    fsid: String,
    source: String,
    target: PathBuf,
    success: bool,
}

fn matching_mount(
    rows: &[MountObservation],
    expected: &MountObservation,
) -> AppResult<Option<MountObservation>> {
    let mut found = rows
        .iter()
        .filter(|row| row.fsid == expected.fsid && row.source == expected.source);
    let result = found.next().cloned();
    if found.next().is_some() || result.as_ref().is_some_and(|row| row.filesystem != "fuse") {
        return Err(AppError::new(
            "Native mount identity is ambiguous; preserve the session.",
        ));
    }
    Ok(result)
}

pub(in crate::folder) fn observation(
    dir: &Path,
    session: &Session,
) -> AppResult<Option<MountObservation>> {
    let Some(attach) = supervisor::read_record::<AttachResult>(dir, "native-attach-result.json")?
    else {
        return Ok(None);
    };
    if attach.code != Some(0) {
        return Ok(None);
    }
    let expected = attach.mounted.ok_or_else(|| {
        AppError::new("Native mount result lacks its identity; preserve the session.")
    })?;
    let alias = fs::canonicalize(dir)
        .map_err(|e| AppError::io("Resolve native session directory", e))?
        .join("fuse");
    if Path::new(&expected.source) != alias || session.dragonfly.is_none() {
        return Err(AppError::new(
            "Native mount source differs from its session.",
        ));
    }
    matching_mount(&query::<Vec<MountObservation>>(&["mounts"])?, &expected)
}

pub(in crate::folder) fn startup_failed_without_mount(dir: &Path) -> AppResult<bool> {
    if let Some(result) = supervisor::read_record::<AttachResult>(dir, "native-attach-result.json")?
    {
        return Ok(matches!(result.code, Some(1 | 2 | 64 | 77)) && result.mounted.is_none());
    }
    Ok(
        supervisor::read_record::<bool>(dir, "native-attach-attempt.json")?.is_none()
            && supervisor::read_record::<supervisor::BackendResult>(dir, "backend-result.json")?
                .is_some(),
    )
}

pub(in crate::folder) fn previous_boot(session: &Session) -> AppResult<bool> {
    let binding = session
        .dragonfly
        .as_ref()
        .ok_or_else(|| AppError::new("Native session binding missing."))?;
    Ok(binding.boot != boot()?)
}

pub(in crate::folder) fn unmount(
    runtime: &Runtime,
    c: UnmountCommand,
    output: Output,
    source_only: bool,
) -> AppResult<()> {
    let owner = caller()?;
    if c.tag.is_some() {
        return Err(AppError::new(
            "Directory unmount does not accept mapper tags.",
        ));
    }
    let requested = fs::canonicalize(&c.target)
        .map_err(|e| AppError::io("Resolve native session target", e))?;
    let mut candidates = Vec::new();
    for (dir, session) in runtime.sessions()? {
        let current = observation(&dir, &session)?;
        let by_source = session.source == requested;
        let by_target = !source_only
            && (session.mountpoint == requested
                || current.as_ref().is_some_and(|row| row.target == requested));
        if by_source || by_target {
            candidates.push((dir, session, current, by_source));
        }
    }
    if candidates.len() != 1 {
        return Err(AppError::new(
            "Target must identify exactly one native directory session owned by you.",
        ));
    }
    let (dir, mut session, current, by_source) = candidates.pop().unwrap();
    if c.volume_type != VolumeType::Auto && c.volume_type != session.backend {
        return Err(AppError::new(
            "Requested backend differs from the native session.",
        ));
    }
    let binding = session
        .dragonfly
        .as_ref()
        .ok_or_else(|| AppError::new("Native session binding missing."))?;
    if binding.uid != owner.uid {
        return Err(AppError::new(
            "Native session belongs to a different caller.",
        ));
    }
    if previous_boot(&session)? {
        let alias = fs::canonicalize(&dir)
            .map_err(|e| AppError::io("Resolve previous native session", e))?
            .join("fuse");
        if query::<Vec<MountObservation>>(&["mounts"])?
            .iter()
            .any(|row| Path::new(&row.source) == alias)
        {
            return Err(AppError::new(
                "A current mount uses the old session source; preserve both.",
            ));
        }
        let archive = archive_failed_session(&runtime.path, &dir)?;
        return Err(AppError::new(format!(
            "Previous-boot directory session has no confirmed close; evidence retained at {}. You can reopen the vault.",
            archive.display()
        )));
    }
    if by_source && Identity::read(&requested)? != session.source_identity {
        return Err(AppError::new(
            "Encrypted source was replaced; native session retained.",
        ));
    }
    if session.process.is_none() {
        session.process = supervisor::read_record(&dir, "backend-process.json")?;
    }
    if let Some(process) = supervisor::read_record::<Process>(&dir, "native-close-process.json")? {
        if alive(&process)? {
            return Err(AppError::new(
                "Native unmount is still running; session retained.",
            ));
        }
    }
    if startup_failed_without_mount(&dir)? {
        for process in [session.process.as_ref(), session.supervisor.as_ref()]
            .into_iter()
            .flatten()
        {
            if alive(process)? {
                return Err(AppError::new(
                    "Failed startup still owns a live process; session retained.",
                ));
            }
        }
        let archive = archive_failed_session(&runtime.path, &dir)?;
        return Err(AppError::new(format!(
            "Failed unmounted startup retained at {}. You can retry mounting.",
            archive.display()
        )));
    }
    let attach = supervisor::read_record::<AttachResult>(&dir, "native-attach-result.json")?
        .filter(|result| result.code == Some(0))
        .and_then(|result| result.mounted)
        .ok_or_else(|| {
            AppError::new("Native mount acquisition was not confirmed; session retained.")
        })?;
    let receipt = supervisor::read_record::<CloseResult>(&dir, "native-close-result.json")?;
    let already_closed = receipt.as_ref().is_some_and(|receipt| {
        receipt.success && receipt.fsid == attach.fsid && receipt.source == attach.source
    });
    if let Some(row) = current {
        if already_closed {
            return Err(AppError::new(
                "A mount remains after recorded close; session retained.",
            ));
        }
        if !by_source && row.target != requested {
            return Err(AppError::new(
                "Mounted target moved; refusing its replacement. Use the current target or original source.",
            ));
        }
        if row.target.file_name() != Some(binding.leaf.as_os_str()) {
            return Err(AppError::new(
                "Native mounted leaf changed; session retained.",
            ));
        }
        let parent = directory(
            row.target
                .parent()
                .ok_or_else(|| AppError::new("Native mounted parent missing."))?,
        )?;
        if held_identity(&parent)? != binding.parent {
            return Err(AppError::new(
                "Native target parent changed; session retained.",
            ));
        }
        // The native helper rechecks both the FSID and the root-private source
        // alias immediately before ordinary unmount. Do not stat a dead FUSE
        // root: that probe can itself block in the failed filesystem.
        let parentfd = parent.as_raw_fd();
        let mut command = native_command()?;
        command
            .args(["unmount", &row.fsid, &parentfd.to_string()])
            .arg(&binding.leaf)
            .arg(&row.source)
            .stdout(Stdio::piped())
            .stderr(Stdio::piped());
        unsafe {
            command.pre_exec(move || {
                let flags = libc::fcntl(parentfd, libc::F_GETFD);
                if flags < 0 || libc::fcntl(parentfd, libc::F_SETFD, flags & !libc::FD_CLOEXEC) < 0
                {
                    return Err(std::io::Error::last_os_error());
                }
                Ok(())
            });
        }
        let child = command
            .spawn()
            .map_err(|e| AppError::io("Start native normal unmount", e))?;
        let recorded = process_snapshot(child.id()).and_then(|process| {
            process
                .map(|process| {
                    supervisor::write_record(&dir, "native-close-process.json", &process)
                })
                .transpose()
        });
        let native = child
            .wait_with_output()
            .map_err(|e| AppError::io("Wait for native normal unmount", e))?;
        supervisor::write_record(
            &dir,
            "native-close-result.json",
            &CloseResult {
                fsid: row.fsid.clone(),
                source: row.source.clone(),
                target: row.target.clone(),
                success: native.status.success(),
            },
        )?;
        recorded?;
        if !native.status.success() {
            return Err(AppError::new(
                "Directory is busy or native unmount failed; session preserved. Close consumers and retry.",
            ));
        }
        session.mountpoint = row.target;
    } else if !already_closed {
        return Err(AppError::new(
            "Mount row is absent without a successful native close result; session retained.",
        ));
    } else if let Some(receipt) = receipt {
        session.mountpoint = receipt.target;
    }
    if observation(&dir, &session)?.is_some() {
        return Err(AppError::new(
            "Original native mount remains; session retained.",
        ));
    }
    let parent = directory(
        session
            .mountpoint
            .parent()
            .ok_or_else(|| AppError::new("Native target parent missing."))?,
    )?;
    if held_identity(&parent)? != binding.parent
        || Identity::read(&session.mountpoint)? != binding.underlay
    {
        return Err(AppError::new(
            "Native target underlay changed after close; session retained.",
        ));
    }
    finish_close(runtime, dir, session, output)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn row(source: &str) -> MountObservation {
        MountObservation {
            fsid: "0102030405060708".into(),
            target: "/tmp/mount".into(),
            source: source.into(),
            filesystem: "fuse".into(),
            readonly: false,
        }
    }

    #[test]
    fn reused_fsid_does_not_authorize_another_source() {
        let old = row("/var/run/old/fuse");
        let new = row("/var/run/new/fuse");
        assert!(matching_mount(&[new.clone()], &old).unwrap().is_none());
        assert_eq!(
            matching_mount(&[new.clone()], &new)
                .unwrap()
                .unwrap()
                .source,
            new.source
        );
    }

    #[test]
    fn duplicate_or_foreign_filesystem_is_not_a_close_identity() {
        let expected = row("/var/run/own/fuse");
        assert!(matching_mount(&[expected.clone(), expected.clone()], &expected).is_err());
        let mut foreign = expected.clone();
        foreign.filesystem = "null".into();
        assert!(matching_mount(&[foreign], &expected).is_err());
    }
}
