# Cryptomator CLI and vault parameters

Research checked **2026-12-01**. The upstream CLI, desktop application, CryptoFS library and Lurker's private adapter are different interfaces. This reference covers CLI tag **0.6.2**, the GitHub latest-release API result at capture, and explicitly labels development-only functionality at commit `f09851d3990f4b7dc6f572f8a9eb9a5f2882f439`. It does not infer a CLI release from the desktop version or the development README's example download URL. Commands below are reference examples, not executed storage tests.

## Cheatsheet

```sh
# Released CLI 0.6.2
cryptomator-cli --help
cryptomator-cli --version
cryptomator-cli list-mounters --withDisplayName
cryptomator-cli unlock --help
cryptomator-cli unlock --password:stdin \
  --mounter=org.cryptomator.frontend.fuse.mount.LinuxFuseMountProvider \
  --mountPoint=/path/to/empty-mountpoint /path/to/existing-vault
# Keep the process running. Ctrl+C requests shutdown and unmount.

# Development source only at the recorded commit; absent in release 0.6.2
cryptomator-cli create --password:stdin /path/to/new-vault-directory
```

Sources for release syntax and options: [S1–S6]. Development-only `create`: [S7].

## Actions

| Action | Parameters / result | Availability |
| --- | --- | --- |
| `unlock` | One vault directory, exactly one password source, required `--mounter`; opens CryptoFS and mounts through that provider, then runs in the foreground | CLI 0.6.2 and recorded development source |
| `list-mounters` | `--withDisplayName` optionally appends each provider's friendly name to its Java class name | CLI 0.6.2 and development |
| `help [COMMAND]`, `-h`, `--help` | Usage and command-specific help | CLI 0.6.2 and development |
| `-V`, `--version` | CLI version, not vault format or CryptoFS version | Standard Picocli help options in CLI 0.6.2 |
| `create` | One new directory path plus exactly one password source; creates directory, random masterkeys, wrapped masterkey file and SIV_GCM vault | **Development only** at the recorded commit; 0.6.2 registers no such subcommand |
| Lock / unmount | No independent `lock` or `unmount` command; stopping the running `unlock` process triggers its shutdown hook | CLI lifecycle; official README recommends Ctrl+C |
| Change password, recover password, export recovery key, migrate vault, health check | No corresponding subcommands in either inspected command registry | Desktop/library capabilities must not be presented as CLI flags |

The shutdown hook attempts normal closure. The upstream README documents `GRACEFUL UNMOUNT FAILED` and possible manual Linux FUSE cleanup when open handles prevent unmount. Process exit is therefore not proof of completed unmount. [S1, S2, S3, S7]

## Released CLI parameters

Option spelling is case-sensitive: `--mountPoint` and `--maxCleartextNameLength` use camel case. [S3–S6]

| Parameter | Applies to | Meaning / constraints |
| --- | --- | --- |
| `--password:stdin` | `unlock`; development `create` | Interactive password input through Picocli; exactly one password source is required |
| `--password:env NAME` | Same | Read the password from the named environment variable; the argument is the variable name, not the password |
| `--password:file PATH` | Same | UTF-8 text password file, at most 5,000 bytes; removes one terminal LF. This is a password source, not independent binary keyfile authentication |
| `--mounter CLASS` | `unlock`, required | Fully qualified provider class from `list-mounters`; only providers available to that installation are accepted |
| `--mountPoint PATH` | `unlock` | Required when the chosen provider needs an existing directory, parent or drive letter; accepted shape depends on provider |
| `--volumeName NAME` | `unlock` | Virtual volume display name when provider supports it |
| `--volumeId ID` | `unlock` | Virtual volume identifier; generated UUID if omitted |
| `--mountOption OPTION`, `-mop OPTION` | `unlock`, repeatable | Provider-specific mount flags. Explicit options replace that provider's default flag string rather than simply appending to it |
| `--loopbackHostName NAME` | `unlock` | Hostname for providers advertising loopback-host support |
| `--loopbackPort PORT` | `unlock` | Port for providers advertising loopback-port support, principally WebDAV |
| `--maxCleartextNameLength N` | `unlock` | Positive filename-length limit, up to Java `Integer.MAX_VALUE`; does not override the vault shortening threshold |
| `--withDisplayName` | `list-mounters` | Include provider display names |
| `-v`, `--verbose` | Root, `unlock`; development `create` | Debug logging; lowercase `-v` differs from version `-V` |

Mount options unsupported by a selected provider can be logged and ignored. The 0.6.2 mount builder has a TODO for the read-only capability, not a first-class `--readonly` switch. A provider-specific mount option is a different mechanism. [S4]

Development `create` confirms stdin passwords when attached to a terminal, refuses an already existing destination by using `Files.createDirectory`, and accepts no cipher/KDF/cost flags. Development source also fixes the empty-password-file edge case present in the 0.6.2 password reader; do not assume development behavior in released binaries. [S6, S7]

## Crypto choices and key handling

| Property | Format / library behavior | CLI selection |
| --- | --- | --- |
| Vault format | Version 8 for this CLI generation; authenticated `vault.cryptomator` configuration | No `--format`, upgrade or migration action |
| Cipher suite | Config identifies `SIV_GCM` or supported legacy `SIV_CTRMAC`; development creation fixes `SIV_GCM` | No `--cipher` or mode flag |
| Name encryption | AES-SIV in SIV_GCM | Fixed suite component |
| File-content encryption | AES-GCM in SIV_GCM; file-specific encryption keys | No cipher, key-length or tag-length flag |
| Masterkeys | Separate random 256-bit encryption and 256-bit MAC masterkeys; 512 bits combined | No RSA/EC/public-key recipient generation command |
| Password wrapping | scrypt derives a 32-byte key-encryption key; AES Key Wrap protects masterkeys in `masterkey.cryptomator` | No CLI `--pbkdf`, `--hash`, iteration, memory or salt knobs |
| New masterkey-file defaults in cryptolib 2.2.0 | scrypt cost `N=32768`, block size `r=8`, nonparallel derivation, random 8-byte salt | Library defaults, not CLI parameters; existing files carry their own parameters |
| Password change | Library can unwrap and rewrap the same masterkeys | No inspected CLI command; this does not itself rotate all ciphertext keys |
| Config authentication | JWT authenticated with masterkey-derived material; algorithm support includes HS256/HS384/HS512 | Internal authenticated metadata; no document-signing/key-certification interface |
| Hash size | Depends on the chosen internal primitive | No generic hash-size control; 256-bit AES keys, 512-bit combined masterkey material and SHA/HMAC output sizes describe different things |

Sources: official architecture and vault cryptography documentation [S8, S11], exact cryptolib 2.2.0 implementation [S9] and development create implementation [S7]. The architecture page's sample JSON is an illustration, not a command to edit a live masterkey file. Changing metadata fields manually does not rederive or rewrap keys correctly.

Preserve `masterkey.cryptomator`, `vault.cryptomator` and the ciphertext tree together. Desktop recovery-key and password-management workflows are separate from this CLI. For example, the desktop exposes recovery-key display/reset functions, but the inspected CLI does not register commands for them. [S10]

## Mount providers and platforms

Use `list-mounters` on the actual installation. Linux uses libfuse, macOS providers can use macFUSE/FUSE-T, Windows uses WinFsp, and the upstream CLI offers a WebDAV fallback provider. Drivers remain separate prerequisites. A provider class present in documentation does not guarantee that it is installed or usable on another OS. [S1, S4]

The documented WebDAV fallback class is `org.cryptomator.frontend.webdav.mount.FallbackMounter`. Selecting it starts a loopback WebDAV service instead of providing the direct FUSE route. WebDAV has different performance, file-size and OS integration constraints; it is not an encryption-algorithm alternative. [S1]

## Lurker integration

Lurker **does not bundle the upstream `cryptomator-cli` interface**. Its own Java adapter uses pinned CryptoFS **2.8.0**, cryptolib **2.2.0** and FUSE-NIO **5.1.0**, with a private reduced Java runtime and platform integration. These numbers are component versions, not upstream CLI versions.

Private adapter actions are `init EXISTING_EMPTY_DIRECTORY`, `mount VAULT MOUNTPOINT`, `--version` and `--capabilities`. Credentials arrive as one nonempty UTF-8 stdin line, with no password environment/argv or upstream `--password:*` interface. It fixes vault format 8/SIV_GCM and upstream scrypt wrapping, exposes no generic cipher, keyfile or KDF tuning, and performs no implicit migration.

The private source also contains internal `--readonly`, macOS `--fenced-mountpoint` and FreeBSD `--managed-close SESSION_DIR` protocol controls. These are not upstream CLI options or promises of a public Lurker access-mode selector. Lurker owns session supervision and normal-close verification; platform-specific wrappers implement the relevant mount contract. There is no WebDAV fallback in Lurker's adapter.

Local evidence: `native/folder/cryptomator/README.md`, `native/folder/cryptomator/src/main/java/org/lurker/cryptomator/Main.java`, `native/folder/cryptomator/dependencies.lock.json`, `DIRECTIVES/LLM/ENCRYPTION.md`.

## Sources

- [S1] Release README: https://github.com/cryptomator/cli/blob/0.6.2/README.md
- [S2] Released command registry: https://github.com/cryptomator/cli/blob/0.6.2/src/main/java/org/cryptomator/cli/CryptomatorCli.java
- [S3] Unlock action and lifecycle: https://github.com/cryptomator/cli/blob/0.6.2/src/main/java/org/cryptomator/cli/Unlock.java
- [S4] Provider and mount parameters: https://github.com/cryptomator/cli/blob/0.6.2/src/main/java/org/cryptomator/cli/MountSetup.java
- [S5] Provider listing: https://github.com/cryptomator/cli/blob/0.6.2/src/main/java/org/cryptomator/cli/ListMounters.java
- [S6] Password inputs: https://github.com/cryptomator/cli/blob/0.6.2/src/main/java/org/cryptomator/cli/PasswordSource.java
- [S7] Development tree, including Create.java and updated command registry: https://github.com/cryptomator/cli/tree/f09851d3990f4b7dc6f572f8a9eb9a5f2882f439/src/main/java/org/cryptomator/cli
- [S8] Vault/masterkey architecture: https://docs.cryptomator.org/security/architecture/
- [S9] Exact masterkey wrapping implementation: https://github.com/cryptomator/cryptolib/blob/2.2.0/src/main/java/org/cryptomator/cryptolib/common/MasterkeyFileAccess.java
- [S10] Desktop recovery workflow: https://docs.cryptomator.org/desktop/password-and-recovery-key/
- [S11] File/name cryptography: https://docs.cryptomator.org/security/vault/
- Release identity endpoint: https://api.github.com/repos/cryptomator/cli/releases/latest
- Logging options: https://github.com/cryptomator/cli/blob/0.6.2/src/main/java/org/cryptomator/cli/LoggingMixin.java
