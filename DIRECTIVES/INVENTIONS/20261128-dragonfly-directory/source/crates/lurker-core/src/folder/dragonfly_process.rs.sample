//! Public native process metadata; no process-memory access or signal teardown.
use super::Process;
use crate::{AppError, AppResult};
use std::mem::{MaybeUninit, size_of};
use std::ptr::addr_of;

fn failure() -> AppError {
    AppError::new("Cannot verify DragonFly process identity; preserve its session.")
}

unsafe fn project(pointer: *const libc::kinfo_proc, pid: u32) -> AppResult<Option<Process>> {
    // Project only kernel-initialized primitive fields, never struct padding.
    let observed = unsafe { addr_of!((*pointer).kp_pid).read() };
    let status = unsafe { addr_of!((*pointer).kp_stat).cast::<u32>().read() };
    if observed != pid as i32 { return Err(failure()); }
    if status == libc::procstat::SZOMB as u32 { return Ok(None); }
    let seconds = unsafe { addr_of!((*pointer).kp_start.tv_sec).read() };
    let micros = unsafe { addr_of!((*pointer).kp_start.tv_usec).read() };
    if seconds <= 0 || !(0..1_000_000).contains(&micros) { return Err(failure()); }
    Ok(Some(Process { pid, birth: format!("{seconds}:{micros}") }))
}

fn inventory(pid: u32) -> AppResult<Option<Process>> {
    let mut mib = [libc::CTL_KERN, libc::KERN_PROC, libc::KERN_PROC_ALL];
    let mut length = 0;
    if unsafe { libc::sysctl(mib.as_mut_ptr(), 3, std::ptr::null_mut(), &mut length, std::ptr::null_mut(), 0) } != 0
        || length > 16 * 1024 * 1024 { return Err(failure()); }
    let slots = length.div_ceil(size_of::<libc::kinfo_proc>()) + 64;
    let mut entries: Vec<MaybeUninit<libc::kinfo_proc>> = Vec::with_capacity(slots);
    entries.resize_with(slots, MaybeUninit::uninit);
    length = slots * size_of::<libc::kinfo_proc>();
    if unsafe { libc::sysctl(mib.as_mut_ptr(), 3, entries.as_mut_ptr().cast(), &mut length, std::ptr::null_mut(), 0) } != 0
        || length > slots * size_of::<libc::kinfo_proc>() || length % size_of::<libc::kinfo_proc>() != 0 {
        return Err(failure());
    }
    let mut found = None;
    for entry in &entries[..length / size_of::<libc::kinfo_proc>()] {
        let pointer = entry.as_ptr();
        if unsafe { addr_of!((*pointer).kp_pid).read() } == pid as i32 {
            if found.is_some() { return Err(failure()); }
            found = Some(unsafe { project(pointer, pid)? });
        }
    }
    Ok(found.flatten())
}

pub(super) fn snapshot(pid: u32) -> AppResult<Option<Process>> {
    let native_pid = i32::try_from(pid).ok().filter(|pid| *pid > 0).ok_or_else(failure)?;
    let mut mib = [libc::CTL_KERN, libc::KERN_PROC, libc::KERN_PROC_PID, native_pid];
    for attempt in 0..3 {
        let mut info = MaybeUninit::<libc::kinfo_proc>::uninit();
        let mut length = size_of::<libc::kinfo_proc>();
        let code = unsafe { libc::sysctl(mib.as_mut_ptr(), 4, info.as_mut_ptr().cast(), &mut length, std::ptr::null_mut(), 0) };
        let error = (code != 0).then(std::io::Error::last_os_error);
        if error.as_ref().and_then(std::io::Error::raw_os_error) == Some(libc::EINTR) && attempt < 2 { continue; }
        // This kernel omits unreaped zombies from PID queries. ALL distinguishes
        // that native observation from a genuinely absent/reaped PID.
        if (code == 0 && length == 0) || error.as_ref().is_some_and(|e| matches!(e.raw_os_error(), Some(libc::ENOENT | libc::ESRCH))) {
            return inventory(pid);
        }
        if code != 0 || length != size_of::<libc::kinfo_proc>() { return Err(failure()); }
        return unsafe { project(info.as_ptr(), pid) };
    }
    unreachable!("bounded native query returns on its last attempt")
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::process::{Command, Stdio};
    use std::time::{Duration, Instant};

    #[test]
    fn native_process_layout_matches_public_c_headers() {
        let temporary = tempfile::tempdir().unwrap();
        let source = temporary.path().join("process-abi.c");
        let binary = temporary.path().join("process-abi");
        std::fs::write(&source, include_str!("dragonfly_process_abi.c")).unwrap();
        assert!(Command::new("cc").args(["-std=gnu11", "-Wall", "-Wextra", "-Werror"])
            .arg(&source).arg("-o").arg(&binary).status().unwrap().success());
        let output = Command::new(binary).output().unwrap();
        assert!(output.status.success());
        let native: Vec<usize> = String::from_utf8(output.stdout).unwrap().split_whitespace().map(|s| s.parse().unwrap()).collect();
        assert_eq!(native, [size_of::<libc::kinfo_proc>(), std::mem::offset_of!(libc::kinfo_proc, kp_pid),
            std::mem::offset_of!(libc::kinfo_proc, kp_stat), std::mem::offset_of!(libc::kinfo_proc, kp_start),
            size_of::<libc::timeval>(), size_of::<libc::procstat>(), libc::procstat::SZOMB as usize]);
    }

    #[test]
    fn native_birth_and_cooperative_exit_are_distinct_from_reaping() {
        let current = snapshot(std::process::id()).unwrap().unwrap();
        assert_eq!(current.birth, snapshot(current.pid).unwrap().unwrap().birth);
        let mut child = Command::new("/bin/cat").stdin(Stdio::piped()).stdout(Stdio::null()).stderr(Stdio::null()).spawn().unwrap();
        let pid = child.id();
        assert!(snapshot(pid).unwrap().is_some());
        drop(child.stdin.take());
        let started = Instant::now();
        while snapshot(pid).unwrap().is_some() {
            assert!(started.elapsed() < Duration::from_secs(5));
            std::thread::sleep(Duration::from_millis(10));
        }
        assert_eq!(unsafe { libc::kill(pid as i32, 0) }, 0, "unreaped child still exists");
        assert!(child.wait().unwrap().success());
        assert!(snapshot(pid).unwrap().is_none());
        assert!(snapshot(0).is_err());
    }
}
