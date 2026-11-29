# DragonFly jFUSE header-port experiment — dormant

Status: **REFERENCE ONLY / NOT A PRODUCT ROUTE**. This separate 2026-11-29
experiment is preserved for future review under the first-release policy in
`../README.md`. It was never connected to Lurker's source, builder, dependency
lock, staging, installed package or normal test discovery. No active product
code needs reverting. Do not activate or resume it without a future user decision.

## Purpose and method

The remaining Cryptomator assignment needs a native JVM/FUSE provider. Upstream
jFUSE documents adding a platform by copying a module and regenerating bindings
against that platform's headers. This experiment assessed that ordinary porting
procedure, using released jFUSE **0.8.0**, commit
`c21528fe2f5629d0bb04e33e6e4c0f1e463106cb`, and the native DPorts jextract package.
The earlier source-discovery receipt names the newer `f98d48e...` snapshot;
the actual module build and callback controls used the released `c21528fe...` base.

It copied the upstream libfuse2 mac module into an isolated `jfuse-dragonfly`
module, registered DragonFlyBSD/amd64, and regenerated 17 Java binding files
from the guest's actual headers. Small wrappers were adapted to native stat
field names, unsigned mode/link fields, 64-bit statvfs counts, ENOATTR and
available open flags. The birth-time fallback follows the upstream Linux
module's ctime policy; it does not establish native birth-time support.

This is still a new, unqualified platform port. A documented generator and
passing ABI controls do not make the resulting provider proven product support.
The experiment stopped before adding mount authorization or a replacement
shutdown mechanism. It restored none of the older archived provider/bridge,
locked-memory bootstrap or close-authority framework.

Published procedure and source:
https://github.com/cryptomator/jfuse/blob/f98d48e62d537965bde19e686225aa2608747333/README.md#adding-a-new-platform
https://github.com/cryptomator/jfuse/tree/c21528fe2f5629d0bb04e33e6e4c0f1e463106cb

## Results and limits

All builds and controls ran on DragonFly, using OpenJDK25, native libfuse2 and
native headers. The final control passed **34 assertions and eight actual
C-to-Java callbacks**, with **zero mount operations**. It exercised getattr,
create, read, write, fsyncdir, mkdir, chmod and statfs; checks included UTF-8,
64-bit offsets/handles/counts, unsigned mode bits and EIO propagation. The
fsyncdir result proves callback argument/error marshalling only. It does not
prove that Cryptomator synchronizes a real backing directory.

The first callback control exposed signed mode widening and failed. The final
control includes the corrected create/chmod/mkdir conversions. Earlier compile
and callback failures remain in the evidence; they have not become passes.

Unresolved release requirements include:

- Ordinary caller mount authorization: current DragonFly FUSE mounting requires
  root. No new privileged bridge or adopted-FD route was implemented here.
- Safe normal/busy/failed close: the copied upstream mount and close code is
  unchanged. Its native unmount/disposal behavior has not been qualified for
  this host. The public integrations `Mount` API inspected exposes unmount/close,
  without a public loop-completion wait method. This observation alone does not
  prove a safe integration impossible, and supplies no lifecycle pass.
- Actual Cryptomator provider integration, mounted directory fsync/error
  handling, privacy, payload persistence, installed runtime/notices and frontend
  qualification. The product still pins jFUSE0.7.3, not this experiment's 0.8.0.
- The already-demonstrated kernel write-error/capacity defect. This experiment
  supplies no repair or evidence that a different encryption engine avoids it.

Known prototype rough edges are retained rather than polished into a new
release route: the copied optional Maven cleanup profile still names `mac/extr`;
the generation filter still lists absent ENODATA/O_DSYNC constants; jextract
does not generate bitfield accessors. No workaround was invented for these.

## Preserved material

- `platform-port.patch.sample`: exact non-generated source changes against the
  release pin, including the new module. Generated layouts are deliberately
  excluded from this readable sample and preserved in the private snapshot.
- `NativeControl.java.sample`, `native-callback-probe.c.sample`: final native
  test sources. Reflection opens access only inside the isolated test; no
  product test hook was added.
- `LICENSE.sample`: upstream LGPL2.1 license accompanying the derived samples.
- `snapshot.json`: sample hashes, source/artifact identities and evidence paths.

All samples are non-executable and outside product/build/test paths. The full
private snapshot contains **269 source files and the two built JARs**. Every
source file and both JARs were read back off-host and hash-verified. The snapshot
SHA-256 is `32bec423b63174d60a081151d5b72b833d696ae68b4d9086046d018cfeabcbed`.
The isolated temporary upstream repository records the experiment as local commit
`68bd52dbbebf578cc7c8cdb5b4ca9da721f19b15`; it was not pushed upstream.

Private evidence:
`/srv/build/lurker-host-finish-20261128/dragonflybsd/jfuse-standard-module-20261129T051248Z/`.
Collected evidence is mirrored under the canonical host evidence root's
`validation/jfuse-standard-module-20261129T051248Z/` directory. Source snapshots
and samples preserve an experiment, not an installation or resumption procedure.
