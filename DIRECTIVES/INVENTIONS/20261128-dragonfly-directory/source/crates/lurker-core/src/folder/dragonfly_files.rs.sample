//! Caller-only initialization/publication over inherited directory descriptors.
//! This is a short helper invocation, never a privileged filesystem worker.
use super::*;
use std::ffi::{CStr, CString};
use std::os::fd::FromRawFd;
use std::os::unix::ffi::OsStrExt;

enum Tree {
    Directory(Vec<(CString, Tree)>),
    File(Vec<u8>),
}

fn error(what: &str) -> AppError { AppError::io(what, std::io::Error::last_os_error()) }

fn component(name: &std::ffi::OsStr) -> AppResult<CString> {
    let bytes = name.as_bytes();
    if bytes.is_empty() || bytes == b"." || bytes == b".." || bytes.contains(&b'/') {
        return Err(AppError::new("Invalid publication component."));
    }
    CString::new(bytes).map_err(|_| AppError::new("Publication component contains NUL."))
}

fn directory(parent: &File, name: &CStr) -> AppResult<File> {
    let fd = unsafe { libc::openat(parent.as_raw_fd(), name.as_ptr(), libc::O_RDONLY | libc::O_DIRECTORY | libc::O_NOFOLLOW | libc::O_CLOEXEC) };
    if fd < 0 { return Err(error("Open publication directory")); }
    let file = unsafe { File::from_raw_fd(fd) };
    let metadata = file.metadata().map_err(|e| AppError::io("Inspect publication directory", e))?;
    if metadata.uid() != crate::effective_uid() || metadata.mode() & 0o022 != 0 {
        return Err(AppError::new("Publication directory must belong to its actual caller."));
    }
    Ok(file)
}

fn identity(file: &File) -> AppResult<Identity> {
    let metadata = file.metadata().map_err(|e| AppError::io("Inspect published identity", e))?;
    Ok(Identity { device: metadata.dev(), inode: metadata.ino() })
}

fn load(path: &Path, remaining: &mut usize, entries: &mut usize, depth: usize, config: &[u8]) -> AppResult<Tree> {
    if depth > 64 || *entries == 0 { return Err(AppError::new("Initial ciphertext tree exceeds its publication bound.")); }
    *entries -= 1;
    let metadata = fs::symlink_metadata(path).map_err(|e| AppError::io("Inspect initialized ciphertext", e))?;
    if metadata.uid() != crate::effective_uid() { return Err(AppError::new("Initialized ciphertext has a different owner.")); }
    if metadata.is_dir() {
        let mut children = fs::read_dir(path).map_err(|e| AppError::io("Read initialized ciphertext", e))?
            .take(*entries + 1).collect::<Result<Vec<_>, _>>().map_err(|e| AppError::io("Read ciphertext entry", e))?;
        if children.len() > *entries { return Err(AppError::new("Initial ciphertext exceeds its entry bound.")); }
        children.sort_by_key(|entry| entry.file_name().as_bytes() == config);
        let mut values = Vec::new();
        for child in children {
            values.push((component(&child.file_name())?, load(&child.path(), remaining, entries, depth + 1, config)?));
        }
        Ok(Tree::Directory(values))
    } else if metadata.is_file() && metadata.nlink() == 1 && metadata.len() <= *remaining as u64 {
        let file = OpenOptions::new().read(true).custom_flags(libc::O_NOFOLLOW | libc::O_NONBLOCK).open(path)
            .map_err(|e| AppError::io("Open initialized ciphertext", e))?;
        let held = file.metadata().map_err(|e| AppError::io("Inspect open ciphertext", e))?;
        if held.dev() != metadata.dev() || held.ino() != metadata.ino() || held.nlink() != 1 || !held.is_file() {
            return Err(AppError::new("Initialized ciphertext changed during publication."));
        }
        let mut bytes = Vec::new();
        file.take(*remaining as u64 + 1).read_to_end(&mut bytes).map_err(|e| AppError::io("Read initialized ciphertext", e))?;
        *remaining = remaining.checked_sub(bytes.len()).ok_or_else(|| AppError::new("Initialized ciphertext exceeds16MiB."))?;
        Ok(Tree::File(bytes))
    } else {
        Err(AppError::new("Refusing linked, special or oversized initialized ciphertext."))
    }
}

fn write_tree(tree: &Tree, target: &File) -> AppResult<()> {
    let Tree::Directory(entries) = tree else { return Err(AppError::new("Publication root must be a directory.")); };
    for (name, node) in entries {
        match node {
            Tree::Directory(_) => {
                if unsafe { libc::mkdirat(target.as_raw_fd(), name.as_ptr(), 0o700) } != 0 { return Err(error("Reserve new ciphertext directory")); }
                write_tree(node, &directory(target, name)?)?;
            }
            Tree::File(bytes) => {
                let fd = unsafe { libc::openat(target.as_raw_fd(), name.as_ptr(), libc::O_WRONLY | libc::O_CREAT | libc::O_EXCL | libc::O_NOFOLLOW | libc::O_CLOEXEC, 0o600) };
                if fd < 0 { return Err(error("Reserve new ciphertext file")); }
                let mut file = unsafe { File::from_raw_fd(fd) };
                file.write_all(bytes).and_then(|_| file.sync_all()).map_err(|e| AppError::io("Write/sync initialized ciphertext", e))?;
            }
        }
    }
    target.sync_all().map_err(|e| AppError::io("Sync published ciphertext directory", e))
}

fn reserve(parent: &File, name: &CStr) -> AppResult<File> {
    if unsafe { libc::mkdirat(parent.as_raw_fd(), name.as_ptr(), 0o700) } != 0 { return Err(error("Publication target must not already exist")); }
    directory(parent, name)
}

fn accessible(file: &File, path: &std::ffi::OsStr) -> AppResult<()> {
    let reopened = File::open(path).map_err(|e| AppError::io("Caller cannot access publication pathname", e))?;
    if identity(file)? != identity(&reopened)? { return Err(AppError::new("Publication pathname changed.")); }
    Ok(())
}

pub(super) fn dispatch() -> Option<i32> {
    let args: Vec<_> = std::env::args_os().collect();
    if args.get(1).and_then(|s| s.to_str()) != Some("--lurker-dragonfly-folder-files") { return None; }
    let run = || -> AppResult<()> {
        if unsafe { libc::getuid() } == 0 || unsafe { libc::getuid() } != crate::effective_uid()
            || unsafe { libc::getgid() } != unsafe { libc::getegid() } {
            return Err(AppError::new("Invoking-user file helper refuses privileged credentials."));
        }
        unsafe { libc::umask(0o077); }
        let fd = |index: usize| -> AppResult<File> {
            let value = args.get(index).and_then(|s| s.to_str()).and_then(|s| s.parse::<i32>().ok())
                .filter(|number| (3..=65535).contains(number)).ok_or_else(|| AppError::new("Invalid inherited directory descriptor."))?;
            let file = unsafe { File::from_raw_fd(value) };
            let metadata = file.metadata().map_err(|e| AppError::io("Inspect inherited directory", e))?;
            if !metadata.is_dir() || metadata.uid() != crate::effective_uid() || metadata.mode() & 0o022 != 0 {
                return Err(AppError::new("Inherited directory does not belong privately to its caller."));
            }
            Ok(file)
        };
        match args.get(2).and_then(|s| s.to_str()) {
            Some("state") if args.len() == 4 => {
                let path = Path::new(&args[3]);
                if !path.is_absolute() { return Err(AppError::new("An absolute caller state path is required.")); }
                fs::DirBuilder::new().recursive(true).mode(0o700).create(path)
                    .map_err(|e| AppError::io("Create caller-local engine state", e))?;
                let file = OpenOptions::new().read(true).custom_flags(libc::O_DIRECTORY | libc::O_NOFOLLOW).open(path)
                    .map_err(|e| AppError::io("Open caller-local engine state", e))?;
                let metadata = file.metadata().map_err(|e| AppError::io("Inspect caller-local state", e))?;
                if metadata.uid() != crate::effective_uid() || metadata.mode() & 0o077 != 0 {
                    return Err(AppError::new("Engine state must be private to its caller."));
                }
                file.sync_all().map_err(|e| AppError::io("Sync caller-local state", e))?;
                let resolved = fs::canonicalize(path).map_err(|e| AppError::io("Resolve caller-local state", e))?;
                serde_json::to_writer(std::io::stdout(), &resolved).map_err(|e| AppError::new(e.to_string()))?;
            }
            Some("clean") if args.len() == 5 => {
                let source = fd(3)?;accessible(&source, &args[4])?;
                if unsafe { libc::fchdir(source.as_raw_fd()) } != 0 { return Err(error("Enter held initialization")); }
                for entry in fs::read_dir(".").map_err(|e| AppError::io("Inspect private initialization", e))? {
                    let entry = entry.map_err(|e| AppError::io("Inspect initialization entry", e))?;
                    let metadata = fs::symlink_metadata(entry.path()).map_err(|e| AppError::io("Inspect initialization type", e))?;
                    if metadata.is_dir() { fs::remove_dir_all(entry.path()) } else { fs::remove_file(entry.path()) }
                        .map_err(|e| AppError::io("Remove published initialization as caller", e))?;
                }
                source.sync_all().map_err(|e| AppError::io("Sync emptied initialization", e))?;
                print!("{{\"cleaned\":true}}");
            }
            Some("reserve" | "probe") if args.len() == 6 => {
                let parent = fd(3)?;let name = component(&args[4])?;accessible(&parent, &args[5])?;
                if args[2] == "probe" {
                    let mut metadata = std::mem::MaybeUninit::<libc::stat>::uninit();
                    if unsafe { libc::fstatat(parent.as_raw_fd(), name.as_ptr(), metadata.as_mut_ptr(), libc::AT_SYMLINK_NOFOLLOW) } == 0
                        || std::io::Error::last_os_error().raw_os_error() != Some(libc::ENOENT) {
                        return Err(AppError::new("Vault destination must not already exist."));
                    }
                    serde_json::to_writer(std::io::stdout(), &identity(&parent)?).map_err(|e| AppError::new(e.to_string()))?;
                } else {
                    let target = reserve(&parent, &name)?;
                    target.sync_all().and_then(|_| parent.sync_all()).map_err(|e| AppError::io("Sync reserved directory", e))?;
                    serde_json::to_writer(std::io::stdout(), &identity(&target)?).map_err(|e| AppError::new(e.to_string()))?;
                }
            }
            Some("publish") if args.len() == 9 => {
                if args[3] == args[4] { return Err(AppError::new("Source and publication descriptors must differ.")); }
                let source = fd(3)?;let parent = fd(4)?;let name = component(&args[5])?;
                accessible(&source, &args[7])?;accessible(&parent, &args[8])?;
                let config = args[6].as_bytes();
                if ![b"gocryptfs.conf".as_slice(), b"cryfs.config".as_slice(), b"vault.cryptomator".as_slice()].contains(&config) {
                    return Err(AppError::new("Unknown fixed directory format."));
                }
                if unsafe { libc::fchdir(source.as_raw_fd()) } != 0 { return Err(error("Enter held initialization")); }
                let tree = load(Path::new("."), &mut (16 * 1024 * 1024), &mut 8192, 0, config)?;
                let Tree::Directory(entries) = &tree else { unreachable!() };
                if !entries.iter().any(|(name, node)| name.as_bytes() == config && matches!(node, Tree::File(_))) {
                    return Err(AppError::new("Initialized configuration missing; retain private initialization."));
                }
                let target = reserve(&parent, &name)?;
                write_tree(&tree, &target)?;
                parent.sync_all().map_err(|e| AppError::io("Sync publication parent", e))?;
                serde_json::to_writer(std::io::stdout(), &identity(&target)?).map_err(|e| AppError::new(e.to_string()))?;
            }
            _ => return Err(AppError::new("Invalid invoking-user file operation.")),
        }
        Ok(())
    };
    Some(match run() { Ok(()) => 0, Err(_) => { eprintln!("Directory publication failed; private initialization retained.");1 } })
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn existing_destinations_and_special_initialization_are_refused() {
        let temp = tempfile::tempdir().unwrap();
        let parent = File::open(temp.path()).unwrap();
        let name = CString::new("vault").unwrap();
        let first = reserve(&parent, &name).unwrap();
        let original = identity(&first).unwrap();
        assert!(reserve(&parent, &name).is_err());
        assert_eq!(original, identity(&File::open(temp.path().join("vault")).unwrap()).unwrap());
        let source = temp.path().join("source");fs::create_dir(&source).unwrap();
        std::os::unix::fs::symlink("/etc/passwd", source.join("foreign-link")).unwrap();
        assert!(load(&source, &mut 1024, &mut 64, 0, b"cryfs.config").is_err());
        assert!(component(std::ffi::OsStr::new("../other")).is_err());
    }

    #[test]
    fn initialized_bytes_are_synced_into_new_private_entries_without_clobber() {
        let temp = tempfile::tempdir().unwrap();
        let source = temp.path().join("source");fs::create_dir(&source).unwrap();
        fs::write(source.join("cryfs.config"), b"dummy encrypted configuration").unwrap();
        fs::create_dir(source.join("data")).unwrap();fs::write(source.join("data/block"), b"dummy ciphertext").unwrap();
        let tree = load(&source, &mut 1024, &mut 64, 0, b"cryfs.config").unwrap();
        let Tree::Directory(entries) = &tree else { unreachable!() };
        assert_eq!(entries.last().unwrap().0.as_bytes(), b"cryfs.config");
        let parent = File::open(temp.path()).unwrap();let target = reserve(&parent, &CString::new("vault").unwrap()).unwrap();
        write_tree(&tree, &target).unwrap();
        assert_eq!(fs::read(temp.path().join("vault/data/block")).unwrap(), b"dummy ciphertext");
        assert!(write_tree(&tree, &target).is_err());
        assert_eq!(target.metadata().unwrap().mode() & 0o777, 0o700);
        assert_eq!(fs::metadata(temp.path().join("vault/cryfs.config")).unwrap().mode() & 0o777, 0o600);
    }
}
