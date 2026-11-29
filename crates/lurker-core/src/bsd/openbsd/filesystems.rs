//! OpenBSD filesystem dispatch. Native labels stay outside non-FFS payloads.
use super::super::{args, exec, Mounted};
use crate::{AppError, AppResult, CreateFilesystem, VolumeType};
use std::fs::{File, OpenOptions};
use std::io::{Read, Seek, SeekFrom, Write};
use std::os::unix::fs::{MetadataExt, OpenOptionsExt};
use std::path::Path;

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
enum Filesystem {
    Ffs,
    Ntfs,
    Exfat,
    Ext,
    Xfs,
    Apfs,
}

fn readonly_driver(fs: Filesystem) -> bool {
    matches!(fs, Filesystem::Ext | Filesystem::Xfs | Filesystem::Apfs)
}

pub(in crate::bsd) fn filesystem_is_readonly(mapped: &str) -> AppResult<bool> {
    probe(mapped).map(readonly_driver)
}

pub(in crate::bsd) fn validate_filesystem(
    selection: Option<CreateFilesystem>,
    _: VolumeType,
) -> AppResult<()> {
    match selection {
        None | Some(CreateFilesystem::Ufs1 | CreateFilesystem::Ufs2 | CreateFilesystem::Ntfs | CreateFilesystem::Exfat) => Ok(()),
        Some(fs) => Err(AppError::new(format!("OpenBSD cannot create {} as an inner filesystem; select ufs1, ufs2, ntfs or exfat. Ext, XFS and APFS imports are read-only.", fs.as_str()))),
    }
}

fn unit(mapped: &str) -> AppResult<&str> {
    super::device_name(mapped, "sd").or_else(|_| super::device_name(mapped, "vnd"))
}

pub(in crate::bsd) fn make_selected_filesystem(
    mapped: &str,
    selection: Option<CreateFilesystem>,
) -> AppResult<()> {
    validate_filesystem(selection, VolumeType::Softraid)?;
    let selected = selection.unwrap_or(CreateFilesystem::Ufs2);
    let name = unit(mapped)?;
    let mut disk = OpenOptions::new()
        .write(true)
        .open(format!("/dev/r{name}c"))
        .map_err(|e| AppError::io("Open new OpenBSD virtual disk", e))?;
    disk.write_all(&vec![0; 1024 * 1024])
        .map_err(|e| AppError::io("Initialize new OpenBSD label area", e))?;
    disk.sync_all()
        .map_err(|e| AppError::io("Sync new OpenBSD label area", e))?;
    drop(disk);
    exec("/sbin/disklabel", &args(&["-wAT-", name]), Some(b"/ *\n"))?;
    match selected {
        CreateFilesystem::Ufs1 | CreateFilesystem::Ufs2 => {
            let version = if selected == CreateFilesystem::Ufs1 {
                "1"
            } else {
                "2"
            };
            exec(
                "/sbin/newfs",
                &args(&["-q", "-O", version, &format!("/dev/r{name}a")]),
                None,
            )?;
        }
        CreateFilesystem::Ntfs | CreateFilesystem::Exfat => {
            // Both formatters overwrite sector 1. Leave the native disklabel
            // outside partition a so its geometry survives close and reopen.
            exec(
                "/sbin/disklabel",
                &args(&["-E", name]),
                Some(b"d a\na a\n64\n*\nMSDOS\nw\nq\n"),
            )?;
            let label = exec("/sbin/disklabel", &args(&[name]), None)?;
            if !label.lines().any(|line| {
                let fields: Vec<_> = line.split_whitespace().collect();
                fields.len() >= 4 && fields[0] == "a:" && fields[2] == "64" && fields[3] == "MSDOS"
            }) {
                return Err(AppError::new(
                    "New OpenBSD exchange partition has unexpected geometry; refusing format.",
                ));
            }
            let device = format!("/dev/{name}a");
            if selected == CreateFilesystem::Ntfs {
                exec(
                    "/usr/local/sbin/mkntfs",
                    &args(&["-F", "-Q", &device]),
                    None,
                )?;
            } else {
                exec("/usr/local/sbin/mkexfatfs", &args(&[&device]), None)?;
            }
        }
        _ => unreachable!("validated OpenBSD filesystem"),
    }
    Ok(())
}

fn probe(mapped: &str) -> AppResult<Filesystem> {
    let name = unit(mapped)?;
    let mut disk = File::open(format!("/dev/r{name}a"))
        .map_err(|e| AppError::io("Read OpenBSD filesystem signature", e))?;
    let mut bytes = vec![0; 128 * 1024];
    disk.seek(SeekFrom::Start(0))
        .map_err(|e| AppError::io("Seek OpenBSD filesystem", e))?;
    disk.read_exact(&mut bytes)
        .map_err(|e| AppError::io("Read OpenBSD filesystem", e))?;
    signature(&bytes).ok_or_else(|| AppError::new("Unsupported OpenBSD inner filesystem signature; refusing an implicit filesystem fallback."))
}

fn signature(bytes: &[u8]) -> Option<Filesystem> {
    if bytes.get(3..11) == Some(b"NTFS    ") {
        return Some(Filesystem::Ntfs);
    }
    if bytes.get(3..11) == Some(b"EXFAT   ") {
        return Some(Filesystem::Exfat);
    }
    if bytes.get(..4) == Some(b"XFSB") {
        return Some(Filesystem::Xfs);
    }
    if bytes.get(32..36) == Some(b"NXSB") {
        return Some(Filesystem::Apfs);
    }
    if bytes.get(1080..1082) == Some(&[0x53, 0xef]) {
        return Some(Filesystem::Ext);
    }
    for offset in [8192 + 1372, 65536 + 1372] {
        if let Some(value) = bytes.get(offset..offset + 4) {
            let magic = u32::from_le_bytes(value.try_into().unwrap());
            if matches!(magic, 0x00011954 | 0x19540119) {
                return Some(Filesystem::Ffs);
            }
        }
    }
    None
}

pub(in crate::bsd) fn mount_filesystem(
    mapped: &str,
    target: &Path,
    readonly: bool,
) -> AppResult<()> {
    mount_filesystem_with_view(mapped, target, readonly, None)
}

/// `view` is supplied only after the caller verifies its saved VeraCrypt
/// auxiliary generation and native mapping. It is not a caller-selected path.
pub(in crate::bsd) fn mount_filesystem_with_view(
    mapped: &str,
    target: &Path,
    readonly: bool,
    view: Option<&Path>,
) -> AppResult<()> {
    let fs = probe(mapped)?;
    if !readonly && readonly_driver(fs) {
        return Err(AppError::new(
            "The installed OpenBSD driver cannot provide writable access to this filesystem.",
        ));
    }
    let reader = if matches!(fs, Filesystem::Xfs | Filesystem::Apfs) {
        Some(ReaderView::open(mapped, view.ok_or_else(|| AppError::new(
            "This native reader requires the verified VeraCrypt auxiliary image.",
        ))?)?)
    } else {
        None
    };
    let mode = if readonly { "ro" } else { "rw" };
    let owner = crate::new_filesystem::invoking_owner()?;
    let private_options = format!("{mode},uid={},gid={},umask=077", owner.uid, owner.gid);
    let (command, mut argv) = match fs {
        Filesystem::Ffs => (
            "/sbin/mount",
            args(&["-t", "ffs", "-o", if readonly { "ro" } else { "rw,sync" }]),
        ),
        Filesystem::Ntfs => ("/usr/local/bin/ntfs-3g", args(&["-o", &private_options])),
        Filesystem::Exfat => (
            "/usr/local/sbin/mount.exfat-fuse",
            args(&["-o", &private_options]),
        ),
        Filesystem::Ext => ("/sbin/mount", args(&["-t", "ext2fs", "-o", "ro"])),
        // The authorized helper mounts as root; native FUSE permission checks
        // still apply, while allow_other permits the login user to read.
        Filesystem::Xfs => ("/usr/local/bin/fsxfsmount", args(&["-X", "ro,allow_other,default_permissions"])),
        Filesystem::Apfs => ("/usr/local/bin/fsapfsmount", args(&["-X", "ro,allow_other,default_permissions"])),
    };
    if let Some(reader) = &reader {
        argv.extend(args(&["-o", &reader.extent.offset.to_string()]));
        argv.push(reader.path.as_os_str().to_owned());
    } else {
        argv.push(mapped.into());
    }
    argv.push(target.as_os_str().to_owned());
    exec(command, &argv, None)?;
    if let Some(reader) = &reader {
        reader.verify(mapped)?;
    }
    Ok(())
}

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
struct ReaderExtent {
    offset: u64,
    length: u64,
    image_length: u64,
}

/// The existing libyal commands accept an offset, but no length limit. Admit
/// only a terminal `a` partition so their regular-file view ends at exactly
/// the same byte as the selected native partition.
fn reader_extent(label: &str, image_length: u64) -> AppResult<ReaderExtent> {
    let invalid = || AppError::new(
        "The native reader requires one checked terminal OpenBSD a partition within its VeraCrypt image.",
    );
    let number = |key: &str| -> AppResult<u64> {
        let values: Vec<_> = label.lines().filter_map(|line| line.strip_prefix(key)).collect();
        if values.len() != 1 { return Err(invalid()); }
        values[0].trim().parse().map_err(|_| invalid())
    };
    let sector = number("bytes/sector:")?;
    let sectors = number("total sectors:")?;
    if !(512..=65536).contains(&sector) || !sector.is_power_of_two()
        || sectors.checked_mul(sector) != Some(image_length)
    {
        return Err(invalid());
    }
    let rows: Vec<Vec<_>> = label.lines()
        .map(|line| line.split_whitespace().collect::<Vec<_>>())
        .filter(|row| row.first() == Some(&"a:")).collect();
    if rows.len() != 1 || rows[0].len() < 4 || rows[0][3] == "unused" {
        return Err(invalid());
    }
    let count = rows[0][1].parse::<u64>().map_err(|_| invalid())?;
    let offset = rows[0][2].parse::<u64>().map_err(|_| invalid())?;
    if count == 0 || offset.checked_add(count) != Some(sectors) {
        return Err(invalid());
    }
    Ok(ReaderExtent {
        offset: offset.checked_mul(sector).ok_or_else(invalid)?,
        length: count.checked_mul(sector).ok_or_else(invalid)?,
        image_length,
    })
}

struct ReaderView<'a> {
    path: &'a Path,
    file: File,
    identity: (u64, u64, u64),
    extent: ReaderExtent,
}

fn image_identity(metadata: &std::fs::Metadata) -> AppResult<(u64, u64, u64)> {
    if !metadata.is_file() || metadata.uid() != 0 || metadata.mode() & 0o077 != 0 {
        return Err(AppError::new("Native reader image must remain private, root-owned and regular."));
    }
    Ok((metadata.dev(), metadata.ino(), metadata.len()))
}

impl<'a> ReaderView<'a> {
    fn open(mapped: &str, path: &'a Path) -> AppResult<Self> {
        let name = super::device_name(mapped, "vnd")?;
        if path.file_name().is_none_or(|name| name != "volume")
            || path.to_str().is_none_or(|name| name.chars().any(|c| c.is_whitespace() || c.is_control()))
        {
            return Err(AppError::new("Unexpected verified VeraCrypt reader image path."));
        }
        // Hold the original regular vnode while the native reader opens it.
        // No plaintext copy or filesystem implementation is introduced here.
        let file = OpenOptions::new().read(true).custom_flags(libc::O_NOFOLLOW).open(path)
            .map_err(|e| AppError::io("Hold VeraCrypt reader image", e))?;
        let identity = image_identity(&file.metadata()
            .map_err(|e| AppError::io("Inspect held VeraCrypt reader image", e))?)?;
        let label = exec("/sbin/disklabel", &args(&[name]), None)?;
        let reader = Self { path, file, identity, extent: reader_extent(&label, identity.2)? };
        reader.verify(mapped)?;
        Ok(reader)
    }

    fn verify(&self, mapped: &str) -> AppResult<()> {
        let name = super::device_name(mapped, "vnd")?;
        let held = image_identity(&self.file.metadata()
            .map_err(|e| AppError::io("Recheck held VeraCrypt reader image", e))?)?;
        let current = image_identity(&std::fs::symlink_metadata(self.path)
            .map_err(|e| AppError::io("Recheck VeraCrypt reader image path", e))?)?;
        let label = exec("/sbin/disklabel", &args(&[name]), None)?;
        if held != self.identity || current != self.identity
            || super::vnode_identity(&format!("/dev/{name}c"))?
                != Some((self.identity.0, self.identity.1))
            || reader_extent(&label, self.identity.2)? != self.extent
        {
            return Err(AppError::new("VeraCrypt reader image or partition identity changed; preserve its session."));
        }
        Ok(())
    }
}

// OpenBSD's FUSE layer labels every source `fusefs`, and its packaged
// ntfs-3g rejects fsname=. Require the expected root daemon to hold exactly
// the source vnode, in addition to the journal's exact mount fsid. Read-only
// libyal readers hold the verified auxiliary regular image, not its vnd node.
fn fuse_holds_mapping(mapped: &str, fs: Filesystem) -> bool {
    let expected = match fs {
        Filesystem::Ntfs => "ntfs-3g",
        Filesystem::Exfat => "mount.exfat-fuse",
        Filesystem::Xfs => "fsxfsmount",
        Filesystem::Apfs => "fsapfsmount",
        _ => return false,
    };
    let Ok(output) = exec("/usr/bin/fstat", &args(&[mapped]), None) else {
        return false;
    };
    reader_holds_source(&output, expected, mapped)
}

fn reader_holds_source(output: &str, expected: &str, source: &str) -> bool {
    if !output.lines().next().is_some_and(|line| line.split_whitespace().next() == Some("USER")) {
        return false;
    }
    output
        .lines()
        .skip(1)
        .filter(|line| {
            let columns: Vec<_> = line.split_whitespace().collect();
            columns.len() >= 10
                && columns[0] == "root"
                && columns[1] == expected
                && columns[2].parse::<u32>().is_ok_and(|pid| pid > 0)
                && columns.last() == Some(&source)
        })
        .count()
        == 1
}

pub(in crate::bsd) fn matches_filesystem_mount(mapped: &str, mount: &Mounted) -> bool {
    matches_filesystem_mount_with_view(mapped, mount, None)
}

pub(in crate::bsd) fn matches_filesystem_mount_with_view(
    mapped: &str,
    mount: &Mounted,
    view: Option<&Path>,
) -> bool {
    let Ok(fs) = probe(mapped) else {
        return false;
    };
    match fs {
        Filesystem::Ffs => mount.source == Path::new(mapped) && mount.filesystem == "ffs",
        Filesystem::Ext => {
            mount.source == Path::new(mapped) && mount.filesystem == "ext2fs" && mount.readonly
        }
        Filesystem::Xfs | Filesystem::Apfs => {
            if !mount.readonly || mount.source != Path::new("fusefs") || mount.filesystem != "fuse" {
                return false;
            }
            let Some(path) = view else { return false; };
            let Ok(reader) = ReaderView::open(mapped, path) else { return false; };
            let Some(source) = path.to_str() else { return false; };
            fuse_holds_mapping(source, fs) && reader.verify(mapped).is_ok()
        }
        _ => {
            mount.source == Path::new("fusefs")
                && mount.filesystem == "fuse"
                && fuse_holds_mapping(mapped, fs)
        }
    }
}

pub(in crate::bsd) fn filesystem_has_posix_ownership(mapped: &str) -> AppResult<bool> {
    Ok(matches!(probe(mapped)?, Filesystem::Ffs))
}
pub(in crate::bsd) fn close_filesystem(_: &str) -> AppResult<()> {
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn signatures_are_explicit_and_unknown_data_is_rejected() {
        let mut bytes = vec![0; 128 * 1024];
        assert_eq!(signature(&bytes), None);
        bytes[65536 + 1372..65536 + 1376].copy_from_slice(&0x19540119u32.to_le_bytes());
        assert_eq!(signature(&bytes), Some(Filesystem::Ffs));
        bytes[3..11].copy_from_slice(b"EXFAT   ");
        assert_eq!(signature(&bytes), Some(Filesystem::Exfat));
        bytes[3..11].copy_from_slice(b"NTFS    ");
        assert_eq!(signature(&bytes), Some(Filesystem::Ntfs));
    }
    #[test]
    fn unsupported_create_selections_fail_before_allocation() {
        assert!(validate_filesystem(Some(CreateFilesystem::Btrfs), VolumeType::Softraid).is_err());
        assert!(validate_filesystem(Some(CreateFilesystem::Ufs1), VolumeType::Raid1c).is_ok());
    }

    #[test]
    fn reader_policy_and_offsets_follow_native_geometry() {
        for fs in [Filesystem::Ext, Filesystem::Xfs, Filesystem::Apfs] {
            assert!(readonly_driver(fs));
        }
        for fs in [Filesystem::Ffs, Filesystem::Ntfs, Filesystem::Exfat] {
            assert!(!readonly_driver(fs));
        }
        let label = "bytes/sector: 4096\ntotal sectors: 8192\n  a: 8160 32 MSDOS\n  c: 8192 0 unused\n";
        let extent = reader_extent(label, 8192 * 4096).unwrap();
        assert_eq!(extent.offset, 32 * 4096);
        assert_eq!(extent.length, 8160 * 4096);
        assert_eq!(extent.offset + extent.length, extent.image_length);
        let label = "bytes/sector: 512\ntotal sectors: 65536\n  a: 65408 128 MSDOS\n";
        assert_eq!(reader_extent(label, 65536 * 512).unwrap().offset, 128 * 512);
    }

    #[test]
    fn auxiliary_reader_rejects_ambiguous_overflowing_and_nonterminal_extents() {
        let label = "bytes/sector: 512\ntotal sectors: 65536\n  a: 65472 64 MSDOS\n";
        for changed in [
            label.replace("65472", "65471"), // would expose the following extent
            label.replace("65472", "65473"),
            label.replace("65472", "0"),
            label.replace("65472", "18446744073709551615"),
            label.replace("MSDOS", "unused"),
            label.replace("512", "513"),
            label.replace("512", "256"),
            label.replace("512", "131072"),
            label.replace("  a:", "  b:"),
            format!("{label}  a: 65472 64 MSDOS\n"),
            format!("{label}bytes/sector: 512\n"),
            format!("{label}total sectors: 65536\n"),
        ] {
            assert!(reader_extent(&changed, 65536 * 512).is_err(), "accepted {changed}");
        }
        assert!(reader_extent(label, 65536 * 512 - 1).is_err());
        assert!(reader_extent(label, 65537 * 512).is_err());
        assert!(reader_extent("bytes/sector: 65536\ntotal sectors: 18446744073709551615\na: 1 0 MSDOS\n", u64::MAX).is_err());
    }

    #[test]
    fn reader_owner_correlation_rejects_foreign_ambiguous_and_replaced_sources() {
        let header = "USER CMD PID FD MOUNT INUM MODE SZ|DV R/W NAME\n";
        let source = "/tmp/.veracrypt_aux_mnt-0123456789abcdef/volume";
        let row = format!("root fsxfsmount 123 3 /tmp 42 -r-------- 67108864 r {source}\n");
        let output = format!("{header}{row}");
        assert!(reader_holds_source(&output, "fsxfsmount", source));
        assert!(!reader_holds_source(&output, "fsapfsmount", source));
        assert!(!reader_holds_source(&output, "fsxfsmount", "/tmp/replaced/volume"));
        assert!(!reader_holds_source(&output.replace("root", "adjutant"), "fsxfsmount", source));
        assert!(!reader_holds_source(&output.replace("123", "0"), "fsxfsmount", source));
        assert!(!reader_holds_source(&format!("{output}{row}"), "fsxfsmount", source));
        assert!(!reader_holds_source(&row, "fsxfsmount", source));
    }
}
