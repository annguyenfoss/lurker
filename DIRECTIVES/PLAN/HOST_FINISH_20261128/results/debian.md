# Debian host finish checkpoint

Branch: `host-finish-20261128-debian`.
Handoff: `c8148ab2010aad831da7984e3ccf965fa08d32ae`, containing all host plans.
The canonical working tree and index were inspected; unrelated changes remain untouched.

## Task-to-case ledger

| Task | Assigned cases / acceptance | Current state |
| --- | --- | --- |
| NTFS-DEPLOY | Debian native package; CLI/helper/desktop and all bundled engines; trusted installed paths, manifests and package integrity | Pending candidate build/install |
| NTFS-PRIVACY | Fresh AES LUKS1, LUKS2, privileged VeraCrypt CLI file containers and retained LUKS2 helper file route; caller 1300 and foreign 65534; three payload opens; separate deliberately permissive old-root preservation | Pending installed candidate |
| NTFS-NAMESPACE | Native NTFS inner plus gocryptfs, CryFS, Cryptomator plaintext over native NTFS; eleven actions each; protected data, worker zero exit, normal close/reopen | Pending installed candidate |
| HAMMER2-NAMESPACE | Same four roles, file-backed fixtures, actual caller 1300, existing official 7.3.4/matching upstream module cohort | Pending NTFS completion and coordinated boot |
| UFS2-UNLINK-DIAGNOSIS | Exact Debian driver/layout/transport evidence to Fedora; disposable equivalent reproduction and actual daemon exit; preserved failed original | Shared Fedora diagnosis gate; no competing correction |
| UFS2-REQUALIFICATION | Native plus three directory scopes; affected installed route and payload close/reopen | Held until remedial gate |

No new cipher permutations, device campaign, kernel development or fault campaign
is assigned. Existing device and other frontend/reboot receipts retain their
original narrower source identities. New affected file-container checks do not
relabel them as current-candidate device qualification.

## Current authoritative preflight

At 2026-11-28 07:22 UTC: Debian 13, Linux/x86_64,
`6.12.118+deb13-cloud-amd64`, boot
`c6e2dbbe-6fd7-4224-976d-0b8cb944230e`; login UID/GID 1300.
Passwordless `sudo -n` works. No active test controller, mapped device, loop or
test mount was observed. Current installed package is
`0.1.0+fresh20261127.e927e40`; `dpkg -V lurker` is empty.

The retained evidence disk was unmounted after a later host boot. Verified
domain attachment `/srv/build/lurker-native-fresh-20261127/debian/fixture-storage.qcow2`,
observed virtio serial `lurker-fresh-debian-`, ext4 UUID
`1f49c989-f748-4493-af93-0f0c58037595`, no holders/consumers, then mounted normally
at `/var/tmp/lurker-native-fresh-20261127-debian-storage`. No formatting occurred.
The separate 1 GiB scratch disk remains closed and untouched.

Resources: 3.8 GiB RAM, no swap; root 2.7 GiB free, `/tmp` 2 GiB tmpfs,
evidence disk about 20 GiB free. Use one Cargo worker, existing managed
Rust 1.100.0 / Python 3.15.2 and verified copied cache on evidence storage;
preserve originals and a continuous 2 GiB free-space floor.
APT refresh and full-upgrade simulation: zero upgrades, no held packages.
Both kernel cohorts remain installed; no autoremove or cohort replacement.

The current `linux_workflow.rs` matches the file at
`4cdd3e6ddd9fb728e12e4260c4e227bddfb34e1c` exactly. The correction initializes
freshly formatted NTFS roots only; ordinary open remains unchanged.
openSUSE candidate, preservation and namespace receipts were reviewed as shared
implementation references, without claiming an installed Debian pass.

## Evidence and next action

Private evidence root:
`/home/adjutant/workspace/engineering/adjutant/lurker/target/goal-validation/host-finish-20261128/debian/`.
Initial inventories, storage/lock checks, maintenance output and prior recipe
inspection are under `preflight/`. Coordination owner/checkpoint is the sibling
`coordination/debian.json`, with atomic claim `coordination/claims/debian`.

Next: build the exact committed workspace remotely, stage the identified native
backends and produce this distro's package, then execute affected installed tests.
All six tasks remain incomplete at this checkpoint. No deep-memory/kernel-debug
operation is currently queued.
