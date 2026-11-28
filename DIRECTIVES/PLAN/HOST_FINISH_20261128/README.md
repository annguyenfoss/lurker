# Independent host goal prompts — 2026-11-28

Start one fresh Codex instance per host and tell it, for example:

```text
Read /home/adjutant/workspace/engineering/adjutant/lurker/DIRECTIVES/PLAN/HOST_FINISH_20261128/archlinux.md and carry it out.
```

Each file is a standalone goal prompt with:

1. Project context, assigned scope and goal.
2. Prerequisites, host/tool access, isolated worktree and evidence locations.
3. Ordered host-specific actions and every retained work tag.
4. Validation benchmark, reporting and definition of done.

Special notes require minimal integration, no overengineering and no invented
kernel behavior or large bespoke replacement system. Use available documented
facilities or established upstream/mainstream patches; stop an ineligible branch,
report the concrete constraint and continue independent eligible tasks.

No parent session, subagents or live central coordinator are needed. Instances
use separate branches/worktrees and short per-host status files for shared-fix
exchange. Canonical source/WIP/historical evidence stays preserved. Instances
commit their host work; final combined integration/release is a later explicit
user/designated-instance step. No new coordination framework is required.

| Host | Standalone goal prompt | Remaining pairs |
| --- | --- | --- |
| Arch Linux | [archlinux.md](archlinux.md) | 1 |
| Debian | [debian.md](debian.md) | 3 |
| Ubuntu | [ubuntu.md](ubuntu.md) | 2 |
| Fedora | [fedora.md](fedora.md) | 2 |
| openSUSE | [opensuse.md](opensuse.md) | 10 |
| Gentoo | [gentoo.md](gentoo.md) | 1 |
| FreeBSD | [freebsd.md](freebsd.md) | 9 |
| NetBSD | [netbsd.md](netbsd.md) | 7 |
| OpenBSD | [openbsd.md](openbsd.md) | 0 |
| DragonFly BSD | [dragonflybsd.md](dragonflybsd.md) | 5 |
| macOS | [macos.md](macos.md) | 5 |

Scope is unchanged: 45 unfinished pairs, 108 work tags, 65 protected FINISHED
pairs. Filesystem support scores stay fixed. OpenBSD has no retained pair work;
its prompt preserves closure and allows only concrete affected shared-change
validation. Do not invent tasks to keep its instance busy.

These are prepared prompts, not execution results. No host instances, worktrees,
builds, live tests or remote host changes were started by this documentation.
manifest.json records scope and each plan's committed revision/hash. Large logs,
artifacts and payloads stay under ignored target/goal-validation/ directories.
