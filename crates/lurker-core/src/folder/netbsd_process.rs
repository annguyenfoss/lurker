//! Kernel process birth identity; directory-backend availability is gated separately.
use super::{process_query_absent, Process};
use crate::{AppError, AppResult};
use std::mem::{size_of, MaybeUninit};
use std::ptr::addr_of;

pub(super) fn snapshot(pid: u32) -> AppResult<Option<Process>> {
    strict_snapshot(observe(pid)?)
}

#[derive(Debug)]
enum Observation {
    Absent,
    Live(Process),
    Exiting,
}

fn strict_snapshot(observation: Observation) -> AppResult<Option<Process>> {
    match observation {
        Observation::Absent => Ok(None),
        Observation::Live(process) => Ok(Some(process)),
        Observation::Exiting => Err(incomplete_birth()),
    }
}

fn incomplete_birth() -> AppError {
    AppError::new("Incomplete NetBSD process birth identity; preserve its session.")
}

pub(super) fn exit_pending(expected: &Process) -> AppResult<bool> {
    Ok(close_observation_pending(expected, &observe(expected.pid)?))
}

fn close_observation_pending(expected: &Process, observation: &Observation) -> bool {
    match observation {
        Observation::Absent => false,
        Observation::Live(process) => process.birth == expected.birth,
        // No death claim: the existing close deadline must keep waiting.
        Observation::Exiting => true,
    }
}

fn birth_observation(
    pid: u32,
    status: i8,
    real_status: u64,
    valid: i64,
    seconds: u32,
    micros: u32,
) -> AppResult<Observation> {
    if status as i32 == libc::LSZOMB as i32 {
        return Ok(Observation::Absent);
    }
    // NetBSD sys/sys/proc.h: SDYING=3, SDEAD=6. fill_kproc2() omits
    // birth fields for these P_ZOMBIE states, before wait() reports SZOMB.
    // p_stat can be an LWP state; use the separate process p_realstat here.
    if valid == 0 && matches!(real_status, 3 | 6) {
        return Ok(Observation::Exiting);
    }
    if valid == 0 || seconds == 0 || micros >= 1_000_000 {
        return Err(incomplete_birth());
    }
    Ok(Observation::Live(Process {
        pid,
        birth: format!("{seconds}:{micros}"),
    }))
}

fn observe(pid: u32) -> AppResult<Observation> {
    let native_pid = i32::try_from(pid)
        .ok()
        .filter(|pid| *pid > 0)
        .ok_or_else(|| AppError::new("Invalid native backend process ID."))?;
    let mut mib = [
        libc::CTL_KERN,
        libc::KERN_PROC2,
        libc::KERN_PROC_PID,
        native_pid,
        size_of::<libc::kinfo_proc2>() as i32,
        1,
    ];
    for attempt in 0..3 {
        let mut info = MaybeUninit::<libc::kinfo_proc2>::uninit();
        let mut length = size_of::<libc::kinfo_proc2>();
        // The kernel writes the native ABI into this aligned storage. Read only
        // the validated primitive fields below, never an entire Rust struct.
        let result = unsafe {
            libc::sysctl(
                mib.as_mut_ptr(),
                mib.len() as u32,
                info.as_mut_ptr().cast(),
                &mut length,
                std::ptr::null_mut(),
                0,
            )
        };
        let error = (result != 0)
            .then(|| std::io::Error::last_os_error().raw_os_error())
            .flatten();
        if process_query_absent(result, length, error) {
            return Ok(Observation::Absent);
        }
        if result != 0 && error == Some(libc::EINTR) && attempt < 2 {
            continue;
        }
        if result != 0 {
            return Err(AppError::io(
                "Cannot verify native backend process; preserve its session",
                std::io::Error::from_raw_os_error(error.unwrap_or(libc::EIO)),
            ));
        }
        if length != size_of::<libc::kinfo_proc2>() {
            return Err(AppError::new(
                "Unexpected NetBSD process identity size; preserve its session.",
            ));
        }
        let pointer = info.as_ptr();
        // Each projection stays a raw pointer; it does not create a reference
        // to potentially uninitialized padding or unrelated ABI fields.
        let observed_pid = unsafe { addr_of!((*pointer).p_pid).read() };
        let status = unsafe { addr_of!((*pointer).p_stat).read() };
        if observed_pid != native_pid {
            return Err(AppError::new(
                "Native backend process identity changed unexpectedly.",
            ));
        }
        let real_status = unsafe { addr_of!((*pointer).p_realstat).read() };
        let valid = unsafe { addr_of!((*pointer).p_uvalid).read() };
        let seconds = unsafe { addr_of!((*pointer).p_ustart_sec).read() };
        let micros = unsafe { addr_of!((*pointer).p_ustart_usec).read() };
        return birth_observation(pid, status, real_status, valid, seconds, micros);
    }
    unreachable!("bounded process query returns on its final attempt")
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn native_exiting_states_remain_unknown_until_terminal_observation() {
        let expected = Process {
            pid: 42,
            birth: "123:456".into(),
        };
        for state in [3, 6] {
            let observation = birth_observation(42, state as i8, state, 0, 0, 0).unwrap();
            assert!(matches!(observation, Observation::Exiting));
            assert!(
                close_observation_pending(&expected, &observation),
                "close must wait"
            );
            assert!(
                strict_snapshot(observation).is_err(),
                "no recovery/death authority"
            );
        }
        assert!(
            birth_observation(42, 3, 2, 0, 0, 0).is_err(),
            "live unknown stays an error"
        );
        assert!(birth_observation(42, 3, 2, 1, 0, 0).is_err());
        assert!(birth_observation(42, 3, 2, 1, 1, 1_000_000).is_err());
        assert!(matches!(
            birth_observation(42, 5, 5, 0, 0, 0).unwrap(),
            Observation::Absent
        ));
        assert!(!close_observation_pending(&expected, &Observation::Absent));
        assert!(close_observation_pending(
            &expected,
            &birth_observation(42, 3, 2, 1, 123, 456).unwrap()
        ));
        assert!(!close_observation_pending(
            &expected,
            &birth_observation(42, 3, 2, 1, 789, 456).unwrap()
        ));
    }

    #[test]
    fn native_identity_distinguishes_live_zombie_and_reaped_children() {
        use std::process::{Command, Stdio};
        use std::time::{Duration, Instant};

        let first = snapshot(std::process::id()).unwrap().unwrap();
        assert_eq!(first.birth, snapshot(first.pid).unwrap().unwrap().birth);
        let mut child = Command::new("/bin/sleep")
            .arg("60")
            .stdin(Stdio::null())
            .stdout(Stdio::null())
            .stderr(Stdio::null())
            .spawn()
            .unwrap();
        let pid = child.id();
        let birth =
            super::super::owned_process_identity(&child).expect("live child birth identity");
        assert_eq!(birth.pid, pid);
        child.kill().unwrap();
        let start = Instant::now();
        loop {
            // A dying task can temporarily lose its user area before SZOMB.
            // That must remain an error, rather than an absence claim.
            match snapshot(pid) {
                Ok(None) => break,
                observation => assert!(
                    start.elapsed() < Duration::from_secs(5),
                    "child did not become a zombie: {observation:?}"
                ),
            }
            std::thread::sleep(Duration::from_millis(10));
        }
        assert_eq!(
            unsafe { libc::kill(pid as i32, 0) },
            0,
            "unreaped zombie still exists"
        );
        child.wait().unwrap();
        assert!(snapshot(pid).unwrap().is_none());
        assert!(snapshot(0).is_err());
    }
}
