//! Ordinary DragonFly process and cached mount observations through the private
//! native-header binding. Root callers execute only administrator-owned tools.
use super::*;

fn native_tool() -> AppResult<PathBuf> {
    let path = private_program("lurker-dragonfly-native")?;
    if crate::effective_uid() == 0 {
        crate::trusted_privileged_executable(&path)
    } else {
        Ok(path)
    }
}

fn query<T: serde::de::DeserializeOwned>(args: &[&str]) -> AppResult<T> {
    let output = Command::new(native_tool()?)
        .args(args)
        .env_clear()
        .env("PATH", "/sbin:/bin:/usr/sbin:/usr/bin:/usr/local/bin")
        .env("LC_ALL", "C")
        .stdin(Stdio::null())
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

#[derive(Deserialize)]
struct MountObservation {
    fsid: String,
    target: PathBuf,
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

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn cached_native_mount_query_observes_root_and_absent_fixture() {
        assert!(mount_identity(Path::new("/")).unwrap().is_some());
        let unmounted = std::env::temp_dir().join(format!("lurker-mount-query-{}", nonce()));
        assert!(mount_identity(&unmounted).unwrap().is_none());
    }
}
