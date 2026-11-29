# DragonFly Cryptomator integration sources

These recovered sources are integrated with the shared builder/core/helper and
private runtime package. Installed CLI/helper acceptance, five plain backing
filesystems, worker/monitor-loss recovery and ordinary reboot persistence passed.
Exact artifact identities and OS limitations are tracked in the host-finish ledger.

The provider uses pinned CryptoFS 2.8.0, fuse-nio-adapter 5.1.0 and jFUSE 0.7.3,
with the host's stock libfuse2. The existing native mount helper owns mounting
and normal unmounting; the Java process runs as the invoking user and receives
the stock `FUSE_DEV_FD` / `FUSE_NO_MOUNT` environment. There is no custom C
bridge, broker protocol, memory allocator, cipher or key-management change.

- `native-layout.patch` adapts the renamed upstream macOS libfuse2 wrappers to
  native DragonFly headers. All eleven original wrapper classes are identical
  between the pinned 0.7.3 sources and the preserved header-port reference.
  `prepare.py` fetches the pinned sources, applies these changes and regenerates
  bindings against the native headers with upstream jextract. JDK25, Maven,
  jextract and the host libfuse2 development headers are build prerequisites.
  The launcher selects the base system's `en_US.UTF-8` locale so Java's native
  pathname encoding supports UTF-8 source and target paths.
- `loop-completion.patch` exposes completion of the existing FUSE loop. It
  waits before resource disposal and retains Java exceptions. Like upstream
  `Fuse.close()`, it does not require the native loop's integer return to be zero.
  Successful native unmount and successful adapter/CryptoFS close remain
  necessary; loop termination alone is not a successful-close receipt.
- `DragonFlyDirectorySync` uses CryptoFS's public ciphertext-path mapping and
  held native directory channels. Rename keeps the held channel valid; invalid
  handles and outstanding handles at close are refused.
- `DragonFlyMain` reuses the validated pilot's lifecycle and the shared Main
  vault operations. Its readiness/close records use the existing protocol1;
  `DirectorySyncControl` is a separate native qualification entry point.

Native pilot002 passed payload write/append/verify, directory/namespace I/O,
foreign-user denial, busy-unmount refusal, stale-source refusal and three
natural zero-exit engine closes. The separate directory-sync control passed
held-directory force after rename, invalid/released-handle refusal and live-handle
close refusal. Later installed acceptance passed 40 CLI checks and three helper
payload cycles; worker/monitor-loss recovery and five matching payload hashes
after an ordinary reboot passed on product source `932ef51`. Earlier backing
receipts retain their original candidate identities.

Pilot001 remains failed: its extra zero-loop-return condition retained the
unmounted worker. An unmodified upstream libfuse 2.9.9 `hello.c` control reproduced
both `writing device: Protocol error` at startup and `reading device: Socket is
not connected` after successful native unmount, exiting1. Pilot002 reports the
loop status explicitly and follows upstream jFUSE close semantics. No OS or
libfuse patch was applied. The failed unmounted worker was identity-checked and
terminated separately; that retirement is not a successful normal close.

Evidence: `/srv/build/lurker-host-finish-20261128/dragonflybsd/cryptomator-stock-fd-20261129/`,
including `mounted-002/receipt.json`, `mounted-002/manifest.json`,
`stock-hello-receipt.json` and guest `directory-sync-003/result.json`.

Upstream platform procedure:
https://github.com/cryptomator/jfuse/blob/f98d48e62d537965bde19e686225aa2608747333/README.md#adding-a-new-platform

Pinned wrapper sources (SHA-256 `7c8d4137a587fa85c9f58b1bc2ac1274685247e916728c8a301057d93364b422`):
https://repo.maven.apache.org/maven2/org/cryptomator/jfuse-mac/0.7.3/jfuse-mac-0.7.3-sources.jar

Stock descriptor implementation and unmodified control:
https://raw.githubusercontent.com/libfuse/libfuse/fuse-2.9.9/lib/mount_bsd.c
https://raw.githubusercontent.com/libfuse/libfuse/fuse-2.9.9/example/hello.c
