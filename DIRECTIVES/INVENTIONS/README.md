# Dormant Lurker inventions

First-release policy: use practical, proven capabilities from upstream projects
and the OS, with established integration practices. Do not invent a new mechanism
to turn an unsupported capability into apparent product support.

This directory preserves Lurker-authored experimental designs for possible future
review. Their value as research does not make them eligible release dependencies.
They are **inactive reference material**, outside application, native backend,
builder, packaging and normal test-discovery paths. Source and patch samples end
in `.sample` and have no execute permission. Do not import, compile, auto-discover,
apply, install or enable them as part of current product workflows.

Reconsideration requires an explicit future user decision, separate review and
qualification. A passing local experiment, a source label saying "userspace",
or an unchanged encryption algorithm does not establish a proven security design.

- `20261128-dragonfly-directory/`: withdrawn custom locked-key arena, native FUSE
  broker/lifecycle, Go-FUSE port, Cryptomator provider and unfinished core adapter.
- `20261129-dragonfly-jfuse-header-port/`: isolated upstream-derived header-port
  experiment and unmounted callback controls; never integrated into the product.

Existing proven product routes remain governed by the normal codebase and
release directives. This archive grants no authorization to resume an experiment.
