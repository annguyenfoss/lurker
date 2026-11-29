use lurker_core::{
    run_buffered, CommandAction, NativeVolumeListResponse, OperationResponse, OutputEntry,
};
use std::env;
use std::io::{IsTerminal, Read, Write};
use std::process::{Command, Output, Stdio};

fn main() {
    if let Some(code) = lurker_core::run_macos_filesystem_supervisor_if_requested() {
        std::process::exit(code);
    }
    if let Some(code) = lurker_core::run_folder_supervisor_if_requested() {
        std::process::exit(code);
    }
    std::process::exit(run());
}

fn run() -> i32 {
    let mut args = env::args().skip(1);
    let mut as_root = false;
    let mut action = args.next();
    if action.as_deref() == Some("--as-root") {
        as_root = true;
        action = args.next();
    }

    match action.as_deref() {
        Some("capabilities") => {
            let check_userspace = match args.next().as_deref() {
                None => false,
                Some("--userspace-readiness") if args.next().is_none() => true,
                _ => return 64,
            };
            let (userspace_ready, userspace_error) =
                userspace_readiness(check_userspace && !as_root);
            println!(
                "{}",
                serde_json::json!({
                    "protocol_version": 3,
                    "directory_backends": true,
                    "native_volume_listing": if native_listing_supported() { Some(1) } else { None },
                    "folder_supervision_protocol": 1,
                    "dragonfly_directory_protocol": if cfg!(target_os = "dragonfly") { Some(1) } else { None },
                    "cryptomator_fence_protocol": if cfg!(target_os = "macos") { Some(1) } else { None },
                    "cryptomator_managed_close_protocol": if cfg!(target_os = "freebsd") { Some(1) } else { None },
                    "freebsd_native_guardian_protocol": if cfg!(target_os = "freebsd") { Some(1) } else { None },
                    "macos_native_guardian_protocol": if cfg!(target_os = "macos") { Some(1) } else { None },
                    "raid1c_members": cfg!(target_os = "openbsd"),
                    "dragonfly_veracrypt_filesystem": cfg!(target_os = "dragonfly"),
                    "noninteractive_sudo": !cfg!(target_os = "macos"),
                    "trusted_privileged_tools": !cfg!(target_os = "macos"),
                    "unprivileged_veracrypt": cfg!(target_os = "linux"),
                    "userspace_backend_protocol": if cfg!(target_os = "linux") { Some(5) } else { None },
                    "userspace_backend_ready": userspace_ready,
                    "userspace_backend_error": userspace_error,
                    "linux_loop_lease_protocol": if cfg!(target_os = "linux") { Some(1) } else { None },
                    "keyfile_authentication": true,
                    "luks_keyslots": cfg!(target_os = "linux"),
                })
            );
            0
        }
        #[cfg(target_os = "linux")]
        Some("loop-lease") => {
            let Some(endpoint) = args.next().filter(|_| !as_root) else {
                return 64;
            };
            if args.next().is_some() {
                return 64;
            }
            match lurker_core::serve_loop_lease(std::path::Path::new(&endpoint)) {
                Ok(()) => 0,
                Err(error) => {
                    eprintln!("{}", error.message);
                    error.exit_code
                }
            }
        }
        Some("list-native") if args.next().is_none() => {
            let response = handle_native_list(as_root);
            let mut stdout = std::io::stdout().lock();
            let _ = serde_json::to_writer(&mut stdout, &response);
            let _ = stdout.write_all(b"\n");
            let _ = stdout.flush();
            0
        }
        Some("run") => {
            let response = handle_run(as_root);
            let mut stdout = std::io::stdout().lock();
            let _ = serde_json::to_writer(&mut stdout, &response);
            let _ = stdout.write_all(b"\n");
            let _ = stdout.flush();
            0
        }
        _ => {
            eprintln!("usage: lurker-helper [--as-root] run | list-native | capabilities");
            64
        }
    }
}

fn userspace_readiness(requested: bool) -> (Option<bool>, Option<String>) {
    #[cfg(target_os = "linux")]
    {
        login_user_readiness(requested, is_root(), || {
            lurker_core::unprivileged_veracrypt_readiness().map_err(|error| error.message)
        })
    }
    #[cfg(not(target_os = "linux"))]
    {
        let _ = requested;
        (None, None)
    }
}

#[cfg(any(target_os = "linux", test))]
fn login_user_readiness(
    requested: bool,
    root: bool,
    probe: impl FnOnce() -> Result<(), String>,
) -> (Option<bool>, Option<String>) {
    // Protocol support is independent of installed dependencies. Never execute
    // user-configured probes in the administrator role or for unrelated queries.
    if !requested || root {
        return (None, None);
    }
    match probe() {
        Ok(()) => (Some(true), None),
        Err(error) => (Some(false), Some(error)),
    }
}

fn native_listing_supported() -> bool {
    cfg!(any(
        target_os = "freebsd",
        target_os = "dragonfly",
        target_os = "netbsd",
        target_os = "openbsd"
    ))
}

fn native_list_error(message: impl Into<String>) -> NativeVolumeListResponse {
    NativeVolumeListResponse {
        ok: false,
        volumes: Vec::new(),
        error: Some(message.into()),
    }
}

fn handle_native_list(as_root: bool) -> NativeVolumeListResponse {
    if !native_listing_supported() {
        return native_list_error("Authorized native listing is supported on BSD only.");
    }
    if is_root() {
        return match lurker_core::list_native_active_volumes() {
            Ok(volumes) => NativeVolumeListResponse {
                ok: true,
                volumes: volumes
                    .into_iter()
                    .filter(|volume| {
                        volume.privilege_mode == lurker_core::PrivilegeMode::Privileged
                    })
                    .collect(),
                error: None,
            },
            Err(error) => native_list_error(error.message),
        };
    }
    if as_root {
        return native_list_error("Authorized native listing requires an effective root identity.");
    }
    match rerun_native_list("pkexec") {
        Ok(response) => response,
        Err(pkexec_error) => match rerun_native_list("sudo") {
            Ok(response) => response,
            Err(sudo_error) => native_list_error(format!("{pkexec_error}\n\n{sudo_error}")),
        },
    }
}

fn rerun_native_list(program: &str) -> Result<NativeVolumeListResponse, String> {
    let current_exe = env::current_exe()
        .map_err(|error| format!("Failed to locate helper executable: {error}"))?;
    let current_exe =
        lurker_core::trusted_privileged_executable(&current_exe).map_err(|error| error.message)?;
    let output = spawn_reexec_action(program, &current_exe, b"", "list-native")?;
    decode_native_list_output(program, output)
}

fn decode_native_list_output(
    program: &str,
    output: Output,
) -> Result<NativeVolumeListResponse, String> {
    if program == "pkexec" && output.status.code() == Some(126) {
        return Ok(native_list_error("Authorization was cancelled."));
    }
    decode_json_output(program, output)
}

fn handle_run(as_root: bool) -> OperationResponse {
    let payload = match read_stdin() {
        Ok(payload) => payload,
        Err(message) => return operation_error(message),
    };
    handle_payload(&payload, as_root)
}

fn handle_payload(payload: &[u8], as_root: bool) -> OperationResponse {
    let command = match serde_json::from_slice::<CommandAction>(payload) {
        Ok(command) => command,
        Err(error) => return operation_error(format!("Failed to decode helper request: {error}")),
    };
    if let Err(error) = lurker_core::validate_request(&command) {
        return operation_error(error.message);
    }

    let user_session = match lurker_core::request_requires_user_session(&command) {
        Ok(value) => value,
        Err(error) => return operation_error(error.message),
    };
    // macOS disk images and VeraCrypt run in the login user session.
    // VeraCrypt owns any platform authorization it needs.
    if user_session
        || command.privilege_mode() == lurker_core::PrivilegeMode::Unprivileged
        || cfg!(target_os = "macos")
        || as_root
        || is_root()
    {
        return run_direct(payload);
    }

    rerun_with_elevation(payload)
}

fn run_direct(payload: &[u8]) -> OperationResponse {
    match serde_json::from_slice::<CommandAction>(payload) {
        Ok(command) => run_buffered(command),
        Err(err) => operation_error(format!("Failed to decode helper request: {err}")),
    }
}

fn rerun_with_elevation(payload: &[u8]) -> OperationResponse {
    match rerun_with_pkexec(payload) {
        Ok(response) => response,
        Err(pkexec_error) => match rerun_with_sudo(payload) {
            Ok(response) => response,
            Err(sudo_error) => operation_error(format!("{pkexec_error}\n\n{sudo_error}")),
        },
    }
}

fn rerun_with_pkexec(payload: &[u8]) -> Result<OperationResponse, String> {
    let current_exe = match env::current_exe() {
        Ok(path) => path,
        Err(err) => return Err(format!("Failed to locate helper executable: {err}")),
    };

    let current_exe =
        lurker_core::trusted_privileged_executable(&current_exe).map_err(|e| e.message)?;
    let output = spawn_reexec("pkexec", &current_exe, payload)?;
    decode_reexec_output("pkexec", output)
}

fn rerun_with_sudo(payload: &[u8]) -> Result<OperationResponse, String> {
    let current_exe =
        env::current_exe().map_err(|err| format!("Failed to locate helper executable: {err}"))?;
    let current_exe =
        lurker_core::trusted_privileged_executable(&current_exe).map_err(|e| e.message)?;
    let output = spawn_reexec("sudo", &current_exe, payload)?;
    decode_reexec_output("sudo", output)
}

fn spawn_reexec(
    program: &str,
    current_exe: &std::path::Path,
    payload: &[u8],
) -> Result<Output, String> {
    spawn_reexec_action(program, current_exe, payload, "run")
}

fn spawn_reexec_action(
    program: &str,
    current_exe: &std::path::Path,
    payload: &[u8],
    action: &str,
) -> Result<Output, String> {
    let executable = lurker_core::trusted_system_executable(program).map_err(|e| e.message)?;
    let mut command = reexec_command(
        &executable,
        program,
        current_exe,
        has_terminal_for_sudo(),
        action,
    );

    let mut child = command
        .spawn()
        .map_err(|err| format!("Failed to start {program} for privileged action: {err}"))?;

    let write_error = child
        .stdin
        .take()
        .and_then(|mut stdin| stdin.write_all(payload).err());
    let output = child
        .wait_with_output()
        .map_err(|err| format!("Failed waiting for {program} helper: {err}"))?;
    // An authorization denial can close stdin before the JSON is delivered.
    // Preserve sudo/polkit's actual diagnosis and always reap the child.
    if let Some(error) = write_error {
        if output.stdout.is_empty() && output.stderr.is_empty() {
            return Err(format!(
                "Failed to forward helper request to {program}: {error}"
            ));
        }
    }
    Ok(output)
}

fn reexec_command(
    executable: &std::path::Path,
    program: &str,
    current_exe: &std::path::Path,
    terminal: bool,
    action: &str,
) -> Command {
    let mut command = Command::new(executable);
    if !terminal {
        if program == "sudo" {
            command.arg("-n");
        }
        if program == "pkexec" {
            command.arg("--disable-internal-agent");
        }
    }
    command
        .arg(current_exe)
        .arg("--as-root")
        .arg(action)
        .stdin(Stdio::piped())
        .stdout(Stdio::piped());
    if program == "sudo" && terminal {
        command.stderr(Stdio::inherit());
    } else {
        command.stderr(Stdio::piped());
    }
    command
}

fn decode_reexec_output(program: &str, output: Output) -> Result<OperationResponse, String> {
    if program == "pkexec" && output.status.code() == Some(126) {
        return Ok(operation_error("Authorization was cancelled."));
    }
    decode_json_output(program, output)
}

fn decode_json_output<T: serde::de::DeserializeOwned>(
    program: &str,
    output: Output,
) -> Result<T, String> {
    if output.stdout.is_empty() {
        let stderr = String::from_utf8_lossy(&output.stderr).trim().to_string();
        if stderr.is_empty() {
            return Err(format!(
                "{program} helper failed with exit status {:?}.",
                output.status.code()
            ));
        }
        return Err(stderr);
    }

    serde_json::from_slice::<T>(&output.stdout)
        .map_err(|err| format!("Failed to decode privileged helper response from {program}: {err}"))
}

fn read_stdin() -> Result<Vec<u8>, String> {
    let mut payload = Vec::new();
    std::io::stdin()
        .read_to_end(&mut payload)
        .map_err(|err| format!("Failed to read helper request: {err}"))?;
    if payload.is_empty() {
        return Err("Helper request was empty.".into());
    }
    Ok(payload)
}

fn is_root() -> bool {
    lurker_core::effective_uid() == 0
}

fn has_terminal_for_sudo() -> bool {
    std::io::stderr().is_terminal()
}

fn operation_error(message: impl Into<String>) -> OperationResponse {
    let message = message.into();
    OperationResponse {
        ok: false,
        logs: vec![OutputEntry::error(message.clone())],
        error: Some(message),
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::os::unix::process::ExitStatusExt;

    #[test]
    fn root_and_unrequested_capabilities_never_probe_userspace_helpers() {
        for (requested, root) in [(false, false), (false, true), (true, true)] {
            assert_eq!(
                login_user_readiness(requested, root, || panic!("must not execute a probe")),
                (None, None)
            );
        }
    }

    #[test]
    fn login_user_readiness_reports_dependencies_separately_from_protocol() {
        assert_eq!(login_user_readiness(true, false, || Ok(())), (Some(true), None));
        assert_eq!(
            login_user_readiness(true, false, || Err("Install the host filesystem driver.".into())),
            (Some(false), Some("Install the host filesystem driver.".into()))
        );
    }

    #[test]
    fn dismissing_polkit_is_a_final_error_instead_of_a_sudo_fallback() {
        let cancelled = || Output {
            status: std::process::ExitStatus::from_raw(126 << 8),
            stdout: Vec::new(),
            stderr: b"dialog dismissed".to_vec(),
        };
        // Ok(false) is deliberately distinct from a transport Err: neither
        // operation nor list authorization may try another route after Cancel.
        let operation = decode_reexec_output("pkexec", cancelled()).unwrap();
        assert!(!operation.ok && operation.error.unwrap().contains("cancelled"));
        let listing = decode_native_list_output("pkexec", cancelled()).unwrap();
        assert!(!listing.ok && listing.volumes.is_empty());
        assert!(listing.error.unwrap().contains("cancelled"));
    }

    #[test]
    fn authorized_listing_reexec_uses_its_own_role_without_password_arguments() {
        let command = reexec_command(
            std::path::Path::new("/usr/bin/sudo"),
            "sudo",
            std::path::Path::new("/usr/libexec/lurker-helper"),
            false,
            "list-native",
        );
        assert_eq!(
            command.get_args().collect::<Vec<_>>(),
            vec![
                "-n",
                "/usr/libexec/lurker-helper",
                "--as-root",
                "list-native"
            ]
        );
        assert!(
            serde_json::from_slice::<NativeVolumeListResponse>(
                br#"{"ok":true,"logs":[],"error":null}"#
            )
            .is_err(),
            "an old operation response cannot silently mean an empty native list"
        );
        let response = native_list_error("authorization required");
        assert!(!response.ok && response.volumes.is_empty());
    }

    #[test]
    #[cfg(not(any(
        target_os = "freebsd",
        target_os = "dragonfly",
        target_os = "netbsd",
        target_os = "openbsd"
    )))]
    fn native_listing_is_unavailable_without_attempting_authorization_on_other_platforms() {
        let response = handle_native_list(false);
        assert!(!response.ok && response.volumes.is_empty());
        assert!(response.error.unwrap().contains("BSD only"));
    }

    #[test]
    fn nonterminal_sudo_cannot_prompt_or_consume_a_password_from_json() {
        let helper = std::path::Path::new("/usr/libexec/lurker/lurker-helper");
        for (program, terminal, expected) in [
            (
                "sudo",
                false,
                vec![
                    "-n",
                    "/usr/libexec/lurker/lurker-helper",
                    "--as-root",
                    "run",
                ],
            ),
            (
                "sudo",
                true,
                vec!["/usr/libexec/lurker/lurker-helper", "--as-root", "run"],
            ),
            (
                "pkexec",
                false,
                vec![
                    "--disable-internal-agent",
                    "/usr/libexec/lurker/lurker-helper",
                    "--as-root",
                    "run",
                ],
            ),
        ] {
            let executable = std::path::Path::new("/usr/bin").join(program);
            let command = reexec_command(&executable, program, helper, terminal, "run");
            assert_eq!(command.get_program(), executable);
            assert_eq!(command.get_args().collect::<Vec<_>>(), expected);
        }
    }

    #[test]
    fn noninteractive_authorization_denial_is_preserved() {
        let output = Output {
            status: std::process::ExitStatus::from_raw(256),
            stdout: Vec::new(),
            stderr: b"sudo: a password is required".to_vec(),
        };
        assert_eq!(
            decode_reexec_output("sudo", output).unwrap_err(),
            "sudo: a password is required"
        );
    }

    #[test]
    fn malformed_payload_is_a_structured_error() {
        let response = run_direct(b"{bad json}");
        assert!(!response.ok);
        assert!(response.error.unwrap().contains("decode helper request"));
    }

    #[test]
    fn unprivileged_requests_fail_directly_without_trying_elevation() {
        let response = handle_payload(br#"{"action":"create","privilege_mode":"unprivileged","target":"unused","size_gb":"1","force":false,"source_kind":"file","volume_type":"luks","cipher":"aes","passphrase":"private"}"#, false);
        assert!(!response.ok);
        #[cfg(target_os = "linux")]
        assert!(response.error.unwrap().contains("supports VeraCrypt"));
        #[cfg(target_os = "macos")]
        assert!(response.error.unwrap().contains("not supported on macos"));
        assert!(handle_payload(b"{invalid", false)
            .error
            .unwrap()
            .contains("decode helper request"));
    }

    #[test]
    fn elevated_output_must_be_valid_json() {
        let output = Output {
            status: std::process::ExitStatus::from_raw(0),
            stdout: b"invalid".to_vec(),
            stderr: vec![],
        };
        assert!(decode_reexec_output("test", output).is_err());
        let response = operation_error("cancelled");
        let output = Output {
            status: std::process::ExitStatus::from_raw(0),
            stdout: serde_json::to_vec(&response).unwrap(),
            stderr: vec![],
        };
        assert!(!decode_reexec_output("test", output).unwrap().ok);
    }

    #[test]
    fn elevation_failures_keep_the_error_message() {
        let output = Output {
            status: std::process::ExitStatus::from_raw(256),
            stdout: vec![],
            stderr: b"authorization cancelled".to_vec(),
        };
        assert_eq!(
            decode_reexec_output("test", output).unwrap_err(),
            "authorization cancelled"
        );
    }

    #[test]
    fn root_detection_matches_effective_identity() {
        assert_eq!(is_root(), lurker_core::probe_system().unwrap().is_root);
    }
}
