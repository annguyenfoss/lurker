# Fresh Linux Cryptomator SDK/sourcekit — 2026-11-27

The native Debian build passed **16 JUnit tests, zero failures/errors/skips**
(BackendTest 9, ManagedCloseTest 7), verification of all **27 locked dependencies**,
both Linux patched modules, private `jdk.net` runtime creation, runtime verification,
version and strict capability probes. Linux still reports
`managed_close_protocol: 0`. This is a private SDK/source regression, not new
mounted behavior or FreeBSD provider admission.

Input was the exact archive of
`e71db1bd6b2d76567fbf0e61cb826a88fa6df817`, SHA-256
`123e7bf0707b6f4f1f64fb5a0d3a46ebe5277d877928f2dfb6771e7b32bf2369`.
All 636 regular source files were checked before/after execution. Native
UID/EUID 1300 used the existing Temurin 25.0.5+8 and Maven 3.9.11, a copied
private offline Maven cache/wrapper, one worker and a 768 MiB heap. No toolchain
installation or network fetch was required. Frozen controller SHA-256:
`9a210f395b36b7648c6fb9b4eea9743d7c0530087d1aff4b7bf3b96e04b8f210`.
Controller PID 81872 and its four recorded command stages are terminal zero.

The fresh SDK contains **176 inventoried files** and copies all **37 exact helper
sourcekit files**. The compiled helper JAR remains byte-identical to the earlier
qualified SDK:
`216831ca8a3b8abadf2d5118056768423e20779ea3e788c9c68e3698dde2d65f`.
The new build records the current uncompiled FreeBSD sourcekit rather than
relabeling the old SDK's metadata. The exact archive also includes
`ManagedCloseInteropFixture.java` as test source; its four FreeBSD cases were
not executed. No test/fixture classes appear in the runtime helper JAR.

Commands and raw logs are retained under private evidence root
`target/goal-validation/native-fresh-20261127/hosts/debian/build/cryptomator-sdk-e71-linux-1/`:
`run-java-gate.py` invokes frozen `scripts/build-cryptomator.py --test`, then the
private runtime module listing, `--version` and `--capabilities`. Maven wrapper
records retain every exact offline argv, output hash and both XML test reports.
The producer's ordinary deprecated-Unsafe warnings are retained in its log;
there was no failed native stage or retry in this run.

| Artifact | SHA-256 |
| --- | --- |
| SDK manifest | `221618253157369d50264bedb777b0e48eea159c46a900bfc55d9a7ac7d05325` |
| Donor `cryptomator-sdk-e71-linux-x86_64.tar.gz` | `2e3ea3d71652932c79c724872fdbec4680eb9440defea6c58fd1c27e39c4657a` |
| Pure logs/provenance `evidence.tar.gz` | `6d4c12005e908f0e9a901e52a932e58d22368e315231316e5a38ae260e5a9873` |
| `completion-index.json` | `5d5b1079d90343e419369334e26140e9af0c3b2c42da80dad05ff8f7216d14fc` |
| Native terminal receipt | `782b65235fc51cb3d808ade12f56504ce4ef6d1d7bf124198ef4c64e95886be6` |

The 40,334,345-byte donor archive has top-level `cryptomator/`. Its complete
inventory and both archives' hashes/CRC were checked again locally. The exact
path/hash were handed to the sole openSUSE operator for import and strict package
staging; this Debian receipt does not claim that separate consumer gate passed.

The owned work-local temporary directory is empty and removed. No compiler/JVM
worker remains. All 165 original SDK hashes and installed e927 CLI/helper/desktop
hashes remain unchanged, with empty `dpkg -V lurker`. The continuous 2 GiB floor
held. Source, cache, new SDK and logs remain in the private Debian build-storage
directory. No FUSE/provider mount, native storage/device operation, installation,
elevation, kernel operation or completed filesystem reopen was performed.
