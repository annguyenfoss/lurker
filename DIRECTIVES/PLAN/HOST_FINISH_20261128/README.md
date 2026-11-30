# Explicit host assignments — 2026-11-28

## Instruction applied to every plan

Write a standalone goal prompt for one independent Codex instance on one host.
Include only the filesystems that have assigned remaining tasks. For each, state
specifically what is already done, cite its evidence, and list exactly what still
needs to be done. Do not include completed pairs, numeric completion/capability
rankings or instructions to implement a filesystem and then skip it. Use concrete
facts, task boundaries and acceptance criteria.

Do not invent additional scope. Ordinary implementation details and directly
required validation for an assigned task are authorized. If a new filesystem,
backend, feature, test campaign or redesign becomes genuinely necessary, explain
the finding and proposed change in a follow-up question, and wait for the user's
answer before that expansion. Continue independent assigned tasks meanwhile.

Do not overengineer or invent kernel behavior. Use available documented native
facilities or established upstream/mainstream patches and minimal integration.
Do not replace missing host capabilities with a bespoke complex system.

## Independent repair authority

A host assignment includes its own diagnosis, eligible fix and validation. There
are no cross-host implementation owners, approval boards or mandatory donor-fix
gates. This overrides old assessment/handoff wording that assigned a shared fix
to Fedora/openSUSE/FreeBSD or required separate investigation authorization.
An instance can modify necessary shared files IN ITS OWN WORKTREE while preserving
existing interfaces and recording integration impact. Ask the user for genuinely
new scope, not for permission to perform an already assigned repair. Final branch
merge/conflict resolution and combined-release testing happen later.

## Host access

For all ten VMs and Buran, use `ssh adjutant@{{ hostname }}` with the actual host
from its plan/inventory. These are development test/build hosts. The user
authorizes sudo freely to root when needed for assigned work, without a password;
use `sudo -n` or `sudo -n -i`. No sudo password handoff is required. This supersedes
older password-required VM notes. Buran's no-reboot/shutdown rule remains in force.
Access authorization does not add tasks to the OpenBSD no-work placeholder.

## Test execution order on each host

**Put only deep-memory inspection or kernel injection/debugging last.** Ordinary
power-loss, forced-dismount and crash tests keep their normal assigned sequence
unless their actual execution needs those techniques. Do not defer them by name
or by a hypothetical need for debugging. Split mixed tasks by actual operation;
only dependent cases follow the delayed diagnostic. This adds no test campaign
and does not revive cut kernel work. Buran still must never reboot/shut down.
Each plan repeats this exact rule and its host-specific conditional cases.

## Launch

Give each fresh instance only its host's absolute plan path, for example:

```text
Read /home/adjutant/workspace/engineering/adjutant/lurker/DIRECTIVES/PLAN/HOST_FINISH_20261128/archlinux.md and carry it out.
```

Each prompt includes context, prerequisites/access, isolated worktree startup,
completed-work facts, exact tasks, validation, reporting and definition of done.
Each instance is authorized to diagnose, repair and validate every assigned task
in its own branch, including directly necessary shared-code changes. No other
instance's remedy, agreement or ownership transfer is required. Separate worktrees
protect concurrent edits. Reusing a ready committed peer fix is optional; its
absence never blocks independent repair. Existing host/resource locks still apply. No instances or
host operations were started by this documentation.

| Host | Goal prompt | Assigned filesystems |
| --- | --- | --- |
| Arch Linux | [archlinux.md](archlinux.md) | ntfs |
| Debian | [debian.md](debian.md) | ufs2, hammer2, ntfs |
| Ubuntu | [ubuntu.md](ubuntu.md) | ufs2, ntfs |
| Fedora | [fedora.md](fedora.md) | ufs2, ntfs |
| openSUSE | [opensuse.md](opensuse.md) | ext4, btrfs, xfs, apfs, ufs1, ufs2, hammer2, ntfs, exfat, zfs |
| Gentoo | [gentoo.md](gentoo.md) | ntfs |
| FreeBSD | [freebsd.md](freebsd.md) | ext4, btrfs, xfs, ufs1, ufs2, hammer2, ntfs, exfat, zfs |
| NetBSD | [netbsd.md](netbsd.md) | ext4, ufs1, ufs2, hammer2, ntfs, exfat, zfs |
| DragonFly BSD | [dragonflybsd.md](dragonflybsd.md) | ext4, ufs1, hammer2, ntfs, exfat |
| macOS | [macos.md](macos.md) | ext4, btrfs, xfs, apfs, exfat |

OpenBSD has no assigned work. Do not launch an instance for it in this round.
openbsd.md is a no-work placeholder so the previously supplied path remains
unambiguous; it assigns no reconnaissance, maintenance, build or test operation.

Scope: 45 assigned OS/filesystem pairs and 108 named tasks. manifest.json contains
only assignments and plan identities, not completed pairs or progress rankings.
Final cross-host integration/release requires a later explicit assignment.
