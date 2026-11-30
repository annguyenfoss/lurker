- NetBSD
  - UFS2
    - Completion: **4/5**
    - Completion judgement: Installed CGD and CryFS payload, permission, normal-close and representative reboot qualification is complete. Two small, explicitly retained mounted-deletion scopes have not executed; stale UFS2 ledger identities also need correction. Live engineering proof remains, so this is not a documentation-only 5/5.
    - Filesystem support: **4/5**, copied unchanged from the finalized capability assessment.
    - Remaining works:
      - **UFS2-DELETE:** Execute the retained UID/EUID 1300 file/directory creation, fsync, unlink/rmdir and absence-after-normal-close/reopen supplement once on native CGD/UFS2 and once in CryFS plaintext over UFS2. Preserve protected baseline hashes and restore scoped user-mount prerequisites. The approved controller needs an idle guest; the separately owned retained CGD/ZFS fixture currently prevents that precondition. The successful old UFS2 image was removed, so the frozen plan uses a minimal new disposable container.
      - **UFS2-LEDGER:** Reconcile UFS2 applicability/evidence pointers with the actual installed `8e09ac8` package, two matrix roles and new supplement receipts, preserving earlier identities and limitations explicitly.
    - Complexity:
      - **UFS2-DELETE — Low:** A bounded two-scope test of existing native/application operations with a drafted sequential controller; no driver, kernel or crypto implementation is identified. Coordination to reach the controller's idle precondition remains necessary.
      - **UFS2-LEDGER — Low:** Finite metadata/pointer correction against known receipts and artifact hashes, followed by recording the supplement outcome.

Evidence was independently inspected on 2026-11-27 at 19:00–19:02 UTC, for the
2026-11-28 assessment round. The inspected source baseline is
`c3c8e926be1e3916569a7b6a246077234225c8d1`; the product tested and still installed is
`8e09ac8779bfd022bff05a8753d351db5611a552`. Private observation files are under
`target/goal-validation/pair-progress-20261128/netbsd/ufs2/`.

The original raw evidence root below is
`target/goal-validation/native-fresh-20261127/hosts/netbsd/`.

- `validation/final-installed8e-matrix.json`, the two UFS2 rows: CGD container and fresh-GUID GPT cases passed actual UID 1300 write/append/verify, normal close and reopen, with native `FFSv2` superblocks and `ffs (log, local)` mount identities. Both record caller ownership/private mode and UID 32767 denial of listing, reads, mkdir and writes. Device UUID was `01fe4d6c-c354-4b60-8828-c14db40d6160`; close returned zero and no mount remained.
- The actual remote `installed-8e09ac8-matrix/{container-ufs2,device-ufs2}/inner-evidence/result.json` receipts pass CryFS's seven create/mount/close operations, UID 1300 payload hashes and final no-mount checks. Their SHA-256 values are respectively `d4e394d702cf2b30acd37693d25ae4d8fcee128bbac1de259eb23a51d46adb1a` and `522b0b9ab94dc79b6daa50fe3a5763c588681e9b0ad617e1d4c8bdfb3524472a`. The freshly read final outer-close logs report `Closed native BSD container`; each `inner-evidence/06-unmount.log` reports `Directory vault closed`. Filtered receipts, mount identities, complete payload hash sets and these raw log excerpts are retained in private `ssh-ufs2-raw-lifecycle.json`.
- `validation/reboot-installed8e.json`, independently reread from the guest's retained result: the physical UFS2 fixture UUID `e31a9fb9-b751-4c7a-b570-4d4dcd9bfa81` passed ordinary mounted reboot between boot identities November 26 23:03:13 and November 27 01:51:18. All five post-append hashes match after reopening as UID 1300; the source wedge changed from `/dev/dk0` to `/dev/dk2`. This is a representative CGD/UFS2 device result, not a new test in this assessment.
- `build/final-installed-matrix.py` and `build/final-installed-device-matrix.py` exercise hardlink, rename and directory fsync. Their `source.unlink()` occurs after close to remove the host-side image, and does not prove unlink within the mounted filesystem. `build/namespace-supplement/frozen-plan.json` explicitly retains six CGD/five CryFS scopes; its UFS2 subset is the two scopes above. Controller SHA-256 is `3aae85f7729af29944366f573433f84e396f5d9efabd9c4ce65012c2f5110c49`. Its all-CGD/vnd-idle assertion runs before fixture creation. Fresh SSH found neither its remote execution directory nor `result.json` at `/srv/lurker-lkl-native-20261127/namespace-supplement-8e-20261127`.
- `cases/applicability-final.json` is concretely stale: its UFS2 CGD reason says installed8e, while `source_commit`, CLI/package hashes and role pointers still identify `dac5010`; the UFS2 CryFS engine pointer also differs from the installed final engine. The passing final matrix supplies the correct identity; this is an evidence-ledger correction, not a failed lifecycle.

Source and installed identity review: `netbsd.rs`, `netbsd/filesystems.rs`,
`netbsd/physical.rs`, `folder/netbsd.rs` and the native CryFS NetBSD patch have no
diff from the installed product source. Native FFS creation selects `newfs -O 2`
and writable mounting selects `rw,log`; required CGD recovery metadata and GPT
identity checks remain explicit. History includes `31c2853` filesystem selection,
`a38fc83` physical CGD recovery and `8e09ac8` trusted native FUSE capabilities.
Shared `folder.rs` has later commits, including `c3dd43b`'s bounded link-count
retry and FreeBSD/OpenBSD integration; these are not newly qualified here.
Existing dirty NetBSD LKL source/build work is a cut experimental route and is
not a UFS2 dependency or actionable remaining task.

Fresh root-key SSH found all four installed executables root-owned mode 0755,
with hashes matching `build/installed-8e09ac8-artifacts.json`: CLI
`29c16368727ff1d776c9d32d133af85142ff8288cb83808ccc86327209ab1ba7`, helper
`6b95679559a70cc9accab82adaa3db5c98e441a66331ac438e1f6fefd1f3d8f2`, desktop
`6b9832cd907889d8c51e6c6cf313ed5c7eb6b87d19d3b6d517aa69a6edda12d4`, CryFS
`e1b3f3c9663acdf3c933e0d40dbb352ccd279ac28b7b8cd135ee2413a8b5c7e8`.
The installed package receipt identifies package SHA-256
`b5b886763cdd8edcc44e20db0332963e6c9be3e3568a9899da6f3ef8cb8803c0`.
Installed helper/Slint callback evidence is in
`validation/final8e-expanded/validation/final-helper-gui8e/result.json`; its
helper hash matches, callback exit is zero, and temporary authorization was
restored. This shared frontend coverage is not a new UFS2-specific GUI run.

Current host state: NetBSD 11.1 GENERIC amd64, boot November 27 08:44:31.
No UFS2 mount or active Lurker/namespace/CryFS/build worker was observed. The
separately owned ZFS pool `lurker_1524-1795774893237520885-5` remains ONLINE,
mounted over cgd0/vnd0 with zero reported read/write/checksum errors; cgd1–7
and vnd1–3 are unused. Its retained `phase-A.json` says
`stopped-for-import-alias-review-preserved`, original PID 1533 is absent, and
`phase-A-resume-v4.py` is absent remotely. This is an idle-preflight dependency,
not a running UFS2 job. Current `vfs.generic.usermount` is zero. Read-only
observations are retained in `ssh-root-inventory.txt` and
`ssh-receipts-artifacts.json`.

Limits: this assessment read scoped local/remote artifacts and representative
raw lifecycle logs; it did not rerun tests, build, mount, grant access, reboot,
clean up or alter the host. Closed successful UFS2 images no longer exist, so
their historical contents were assessed through retained identities, hashes and
receipts. The final native profile's named-user ACL attempt returned unsupported;
FFS WAPBL journaling and normal Unix modes were observed. CryFS's documented
ReFUSE SQLite WAL shared-memory limitation and manual user-mount/device-access
prerequisites remain limitations, not new remediation tasks. There is no claimed
executed mounted-deletion supplement and no observed UFS2 deletion failure.
