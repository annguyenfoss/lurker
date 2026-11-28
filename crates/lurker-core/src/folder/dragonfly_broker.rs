//! Reconnect to the original privileged broker; never detach or signal directly.
use super::{Identity, Process, private_record_metadata};
use crate::{AppError, AppResult};
use serde::{Deserialize, Serialize};
use std::fs;
use std::io::{Read, Write};
use std::os::fd::AsRawFd;
use std::os::unix::fs::{FileTypeExt, MetadataExt};
use std::os::unix::net::UnixStream;
use std::path::Path;
use std::time::Duration;

#[derive(Debug, Serialize, Deserialize)]
pub(super) struct CloseObservation {
    pub normal_unmount: bool,
    pub closed: bool,
    pub events: Vec<serde_json::Value>,
    pub error: Option<String>,
}

fn failure() -> AppError {
    AppError::new("Native folder close cannot be verified; preserve its session.")
}

fn reply(bytes: &[u8], pid: u32, previously_unmounted: bool) -> AppResult<CloseObservation> {
    if bytes.len() > 65536 || (!bytes.is_empty() && !bytes.ends_with(b"\n")) { return Err(failure()); }
    let mut result = CloseObservation { normal_unmount: previously_unmounted, closed: false, events: Vec::new(), error: None };
    for line in bytes.split(|byte| *byte == b'\n').filter(|line| !line.is_empty()) {
        if line.len() > 4096 || result.events.len() >= 128 { return Err(failure()); }
        let event: serde_json::Value = serde_json::from_slice(line).map_err(|_| failure())?;
        if event.get("pid").and_then(|value| value.as_u64()) != Some(pid as u64) { return Err(failure()); }
        match event.get("event").and_then(|value| value.as_str()) {
            Some("normal_unmount_proved") if event["errno"].as_i64() == Some(0) => result.normal_unmount = true,
            Some("closed") if event["errno"].as_i64() == Some(0) && result.normal_unmount => result.closed = true,
            Some(name) if name.ends_with("retained") => result.error = Some("Native broker retained the session.".into()),
            Some("unmount_enter" | "held_close_succeeded" | "held_close_refused") => (),
            _ => return Err(failure()),
        }
        result.events.push(event);
    }
    if result.error.is_some() { result.closed = false; }
    Ok(result)
}

pub(super) fn close(state: &Path, uid: u32, worker: &Process, source: &Identity, fsid: [i32; 2], previously_unmounted: bool) -> AppResult<CloseObservation> {
    if crate::effective_uid() != 0 || uid == 0 { return Err(failure()); }
    let text = state.to_str().ok_or_else(failure)?;
    let suffix = text.strip_prefix("/var/run/ldf-").ok_or_else(failure)?;
    if suffix.is_empty() || text.len() > 60 || !suffix.bytes().all(|b| b.is_ascii_lowercase() || b.is_ascii_digit() || b == b'-') {
        return Err(failure());
    }
    crate::trust::trusted_runtime_directory(state)?;
    let expected = serde_json::json!({"protocol":1,"pid":worker.pid,"source_dev":source.device,
                                     "source_ino":source.inode,"fsid":fsid,"status":0});
    let mut terminal_expected = expected.clone();
    terminal_expected["worker_wait_status"] = serde_json::json!(0);
    terminal_expected["aliases_closed"] = serde_json::json!(true);
    let proof_path = state.join("normal-unmount.json");
    let recorded_unmount = match fs::symlink_metadata(&proof_path) {
        Ok(_) => {
            let bytes = crate::trust::trusted_runtime_file(&proof_path, 1024)?;
            if serde_json::from_slice::<serde_json::Value>(&bytes).map_err(|_| failure())? != expected { return Err(failure()); }
            true
        }
        Err(error) if error.kind() == std::io::ErrorKind::NotFound => false,
        Err(_) => return Err(failure()),
    };
    let terminal_path = state.join("closed.json");
    match fs::symlink_metadata(&terminal_path) {
        Ok(_) => {
            let terminal = crate::trust::trusted_runtime_file(&terminal_path, 1024)?;
            let waited = crate::trust::trusted_runtime_file(&state.join("worker-exit.json"), 1024)?;
            if !recorded_unmount
                || serde_json::from_slice::<serde_json::Value>(&terminal).map_err(|_| failure())? != terminal_expected
                || serde_json::from_slice::<serde_json::Value>(&waited).map_err(|_| failure())? != serde_json::json!({"pid":worker.pid,"wait_status":0}) {
                return Err(failure());
            }
            return Ok(CloseObservation { normal_unmount: true, closed: true,
                events: vec![serde_json::json!({"event":"durable_closed_receipt","pid":worker.pid})], error: None });
        }
        Err(error) if error.kind() == std::io::ErrorKind::NotFound => (),
        Err(_) => return Err(failure()),
    }
    let socket = state.join("control.sock");
    let metadata = fs::symlink_metadata(&socket).map_err(|error| AppError::io("Inspect native folder control", error))?;
    if !metadata.file_type().is_socket() || metadata.uid() != 0 || metadata.mode() & 0o7777 != 0o600 { return Err(failure()); }
    let mut connection = UnixStream::connect(&socket).map_err(|error| AppError::io("Reconnect to native folder broker", error))?;
    connection.set_read_timeout(Some(Duration::from_secs(65))).map_err(|_| failure())?;
    connection.set_write_timeout(Some(Duration::from_secs(2))).map_err(|_| failure())?;
    let (mut peer_uid, mut peer_gid) = (0, 0);
    if unsafe { libc::getpeereid(connection.as_raw_fd(), &mut peer_uid, &mut peer_gid) } != 0 || peer_uid != 0 { return Err(failure()); }
    connection.write_all(format!("{uid} CLOSE\n").as_bytes()).map_err(|_| failure())?;
    let mut bytes = Vec::new();
    let received = (&mut connection).take(65537).read_to_end(&mut bytes);
    let mut observation = reply(&bytes, worker.pid, previously_unmounted || recorded_unmount)?;
    if received.is_err() {
        observation.closed = false;
        observation.error = Some("Native close reply incomplete; preserve the session.".into());
    }
    if observation.closed {
        let proof = crate::trust::trusted_runtime_file(&proof_path, 1024)?;
        if serde_json::from_slice::<serde_json::Value>(&proof).map_err(|_| failure())? != expected { return Err(failure()); }
        let path = state.join("worker-exit.json");
        let file = fs::File::open(&path).map_err(|_| failure())?;
        private_record_metadata(&file)?;
        let record = crate::trust::trusted_runtime_file(&path, 1024)?;
        let value: serde_json::Value = serde_json::from_slice(&record).map_err(|_| failure())?;
        if value != serde_json::json!({"pid":worker.pid,"wait_status":0}) { return Err(failure()); }
        let terminal = crate::trust::trusted_runtime_file(&terminal_path, 1024)?;
        if serde_json::from_slice::<serde_json::Value>(&terminal).map_err(|_| failure())? != terminal_expected { return Err(failure()); }
    }
    Ok(observation)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn missing_mismatched_or_refused_proofs_never_confirm_close() {
        assert!(!reply(b"", 42, false).unwrap().closed);
        assert!(reply(b"{\"event\":\"closed\",\"pid\":41,\"errno\":0}\n", 42, true).is_err());
        assert!(reply(b"{\"event\":\"closed\",\"pid\":42,\"errno\":0}\n", 42, false).is_err());
        let refused = reply(b"{\"event\":\"close_refused_retained\",\"pid\":42,\"errno\":16}\n", 42, false).unwrap();
        assert!(!refused.closed && refused.error.is_some());
        assert!(reply(b"{\"event\":\"normal_unmount_proved\",\"pid\":42,\"errno\":0}", 42, false).is_err());
    }

    #[test]
    fn positive_normal_unmount_can_precede_the_final_retry() {
        let prepared = reply(b"{\"event\":\"normal_unmount_proved\",\"pid\":42,\"errno\":0}\n{\"event\":\"worker_close_unconfirmed_retained\",\"pid\":42,\"errno\":16}\n", 42, false).unwrap();
        assert!(prepared.normal_unmount && !prepared.closed);
        let closed = reply(b"{\"event\":\"closed\",\"pid\":42,\"errno\":0}\n", 42, prepared.normal_unmount).unwrap();
        assert!(closed.closed && closed.normal_unmount);
    }
}
