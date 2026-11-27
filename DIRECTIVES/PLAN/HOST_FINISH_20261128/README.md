# Host completion handoffs — 2026-11-28

Prepared at baseline `56587611dfe5f10a61f552d515701d29e43131f1`. **Plans only; no host agents launched and no host
changes or live engineering tests performed.** Each host file is standalone and
includes its full contract; pass only that file path and a frozen source SHA to
its eventual owner. One agent per host, including six separate Linux distro
owners. No recursive delegation is necessary.

Scope: 45 unfinished pairs, 65 already FINISHED; 26 Completion 4/5, 17 Completion 3/5,
2 Completion 2/5, no docs-only Completion 5/5 at preparation. Support is immutable.
OpenBSD has no retained pair tasks; its handoff preserves closure and handles only
specifically identified future shared-change impact. Eleven plans does not mean
eleven equally sized development backlogs.

| Host | Standalone plan | Remaining pairs |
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

## Coordinator launch and integration sequence

1. Review worktree/index and preserve existing WIP; commit these plans before
   dispatch. Freeze an exact integrated starting SHA. Use host-specific worktrees
   and a compact fork with no full conversation replay. Launch prompt template:
   “Own only HOST on INVENTORY_SSH. Read and execute PLAN_PATH from BASELINE_SHA.
   This plan is your complete handoff. Confirm preflight and case ledger, then
   finish its retained tags, commit atomically and checkpoint concise evidence.
   No children. Request shared-path ownership before edits.” Substitute real values
   from manifest.json; never send credentials in the prompt.
2. One owner per host, one active native/storage controller per host. Eleven
   agents can reason concurrently; this does not authorize eleven simultaneous
   heavy builds or reboots. Measure hypervisor CPU/RAM/storage; start with at most
   two heavy hosts and two Cargo workers each, adjusting from observed headroom.
   Queue heavy build/reboot slots through coordinator while other owners perform
   code/evidence work. Host ownership includes its libvirt domain and storage.
3. Publish shared-path grants and dependencies before changes. openSUSE leads
   new Linux NTFS implementation if required; six distro owners deliver/test the
   existing fix independently. Fedora leads shared UFS2 diagnosis; Debian/Ubuntu
   validate and openSUSE establishes applicability. NetBSD owns the retained ZFS
   fixture, then its idle-gated six supplements. FreeBSD/macOS must serialize
   shared native/lkl protocol/runtime edits; DragonFly owns directory userspace
   port with coordinator grants for shared folder/model/build admission changes.
4. Transfer specific pre-existing FreeBSD guardian WIP to its owner only after
   hashes/review and explicit recorded ownership. Preserve unrelated/cut dirty
   files. Integrate small host commits sequentially, review shared impact and
   issue a new frozen SHA when needed. Do not let later agent report commits be
   mistaken for a tested product candidate or relabel old receipts with new SHAs.
5. Finish small Linux/NetBSD/macOS findings while major FreeBSD/DragonFly/macOS
   integration proceeds. Shared dependencies block only their affected tags.
   Do not wait for one difficult driver to report all other completed pairs.
6. Each owner records results in results/HOST.md, commits individual ready
   milestones and closes tags with raw receipts. Before release, review aggregate
   exact-source/package/helper identities, affected tests, payloads, terminal
   resources and unchanged support across all 110 rows. Request OpenBSD regression
   work only for real shared impact. No wholesale repeat of closed matrices.
7. FINISHED means all retained engineering and reporting is done. 5/5 is strictly
   the docs-only interval. Preserve unresolved tags with real blockers; an
   exhausted run or unsupported speculative port is not a pass. Final coordinator
   report lists nested OS/filesystem completion, immutable support, limitations,
   commits/evidence and remaining work. No push/public release is authorized by
   the planning request alone.

manifest.json is a tracked launch/scope inventory, not execution results. The
per-host plans contain all remaining tags verbatim from the independent pair
assessments. Private raw evidence stays under target/goal-validation/.
