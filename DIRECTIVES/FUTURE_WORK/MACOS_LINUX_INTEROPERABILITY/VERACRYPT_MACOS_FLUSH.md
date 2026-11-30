# Verify VeraCrypt flush forwarding on macOS

Status: open source-review question, recorded for future work. No runtime
flush-forwarding failure was established during the review. This question
affects the existing regular decrypted-file interface as well as the proposed
physical partition route.

## Why this is separate work

The completed package tests prove successful ordinary writes, normal closes and
reopens with matching data. They do not independently demonstrate every storage
layer's cache synchronization or its handling of a failed lower-layer flush.
Retain those passing results under their real scope; do not turn them into a
power-loss guarantee or retroactively label them failed.

The guardian requests a checked backing barrier before reporting successful
storage release. That guarantee needs a correct path through the encryption
service to the actual encrypted source. A successful call on the decrypted
file alone cannot establish the behavior of every lower layer.

## Source findings

The reviewed encryption pin is VeraCrypt
`7afc449f2bc69366e8b67b82ad66201325d318c3`. In `FuseService.cpp`, both the
`fuse_service_fsync` definition and its assignment to the FUSE operations table
are guarded by `TC_LINUX`. The implementation calls the existing
`FlushVolume`, which reaches the backing file's `Flush` method. `File::Flush`
uses `fsync`. The reviewed macOS build therefore does not register that callback.

This is a specific source fact, not proof that macOS loses data or performs no
synchronization. `CoreMacOSX::DismountVolume` also detaches its identified native
image and conditionally invokes global `sync()`. Native unmount and macFUSE may
perform additional synchronization. Their actual order, semantics and error
reporting must be established rather than assumed in either direction.

Lurker's current macOS source patch list is in `scripts/macos_backend.py`.
The recorded UTF-8 and FUSE-T loopback patches do not themselves establish a
macFUSE backing-flush callback. Verify the actual staged source and build defines
before attributing behavior to this pin.

## Chain to verify

```text
application sync and ordinary filesystem unmount
    -> Linux filesystem inside the existing native driver
    -> host barrier on VeraCrypt's private decrypted file
    -> macFUSE request and VeraCrypt handler
    -> synchronization of the encrypted source
    -> checked completion and ordered crypto close
```

Treat filesystem buffers, macOS host cache and physical-device cache as distinct
layers. `fsync`, `F_FULLFSYNC` and device-specific cache synchronization are not
interchangeable simply because they each return zero. Determine the documented
operation applicable to each actual provider and OS version.

Lurker references:

- `native/macos/lkl-guardian.h::lg_barrier` requests host fsync/full synchronization.
- `native/macos/lklfuse-darwin.patch` handles filesystem drain, backing barriers
  and sticky errors in the external userspace driver.
- `native/macos/lkl-guardian-worker.h` reports progress and actual completion.
- `crates/lurker-core/src/macos/filesystems/guardian.rs::close` keeps crypto
  until authenticated live release, then retires the service.

No new kernel mechanism is proposed. Existing published interfaces and ordinary
userspace request tracing are the starting point.

## Proposed investigation

1. Freeze the installed encryption engine, source pin, applied patches, build
   defines, macFUSE version and host OS. Begin with a private disposable file
   container. Record any difference from the qualified package explicitly.
2. Observe whether an explicit sync on `volume.dmg` reaches a FUSE handler and
   whether that handler reaches the encrypted backing descriptor. Use ordinary
   userspace logs or documented tracing; distinguish observed operations from
   inferred global synchronization.
3. Trace normal close and the existing final guardian barrier. Record when the
   native image detaches, when the encrypted source synchronizes, and when the
   service reports success. Do not use process disappearance as a flush receipt.
4. Exercise an ordinary controlled flush-error case with the existing disposable
   fault-control approach. Confirm the error reaches the caller/guardian and
   prevents positive storage release. Do not create a kernel fault-injection
   framework or cut power to Buran.
5. If needed, evaluate the smallest userspace correction using the established
   callback and the documented macOS source synchronization operation. Preserve
   Linux behavior, authorization and exact source ownership. Do not infer that
   enabling one preprocessor branch is sufficient without testing it.
6. Requalify the affected container workflow against the corrected engine and
   exact package. Only then use the same mechanism for a partition provider
   in the separate physical-route phase.

If runtime observation shows that existing native behavior already provides the
required checked barrier, document that proof instead of changing code. If the
behavior is insufficient, record the concrete gap and its effect on claims.

## Acceptance

| Required observation | Meaning |
| --- | --- |
| A successful applicable barrier reaches the identified encrypted source | Synchronization is established at the relevant lower layer, not merely inferred from the decrypted file |
| A failed source flush cannot produce a positive completion reply | Errors remain sticky and crypto/session ownership is preserved |
| Normal close follows filesystem drain and owned worker completion | No premature release or forced teardown hides an error |
| Reopen preserves the assigned payload and namespace | Ordinary product persistence still passes after any correction |
| The receipt distinguishes file and physical source proofs | A file result does not admit arbitrary devices or hardware-cache claims |

If a product/engine change is made, use the applicable remote workspace,
backend/package checks and targeted installed CLI tests. Do not rebuild unchanged
engines or rerun unaffected filesystem campaigns solely to populate a report.
Keep ad-hoc qualification and public signing separate.

## Stop conditions and reporting

Stop a repair that requires new kernel behavior or a speculative storage
protocol. Preserve its evidence and report the limit. Do not replace a failed
checked operation with unconditional success, a delay, global `sync()` alone,
forced unmount or a broad service kill.

The future result must say whether existing behavior was sufficient, a conventional
userspace correction was required, or a concrete unsupported condition remains.
Do not describe an unexecuted source concern as a confirmed runtime defect.

## Primary sources

Pinned FUSE callbacks and backing flush method:

https://raw.githubusercontent.com/veracrypt/VeraCrypt/7afc449f2bc69366e8b67b82ad66201325d318c3/src/Driver/Fuse/FuseService.cpp

https://raw.githubusercontent.com/veracrypt/VeraCrypt/7afc449f2bc69366e8b67b82ad66201325d318c3/src/Platform/Unix/File.cpp

Pinned macOS dismount ordering:

https://raw.githubusercontent.com/veracrypt/VeraCrypt/7afc449f2bc69366e8b67b82ad66201325d318c3/src/Core/Unix/MacOSX/CoreMacOSX.cpp

Consult the exact target host's native `fsync(2)`, `fcntl(2)` and relevant device
API documentation when selecting operations. Do not use documentation for a
different FUSE implementation to assert this engine's actual runtime behavior.
