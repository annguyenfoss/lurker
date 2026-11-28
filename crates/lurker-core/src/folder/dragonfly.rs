//! Native broker ownership added to the shared directory session journal.
use super::*;
use crate::new_filesystem::Owner;

const NATIVE_SCHEMA: u32 = 2;

#[derive(Clone, Debug, Serialize, Deserialize)]
pub(super) struct Lease {
    pub protocol: u32,
    pub uid: u32,
    pub gid: u32,
    pub boot: [i64; 2],
    pub state: PathBuf,
    pub underlay: Identity,
    pub fsid: Option<[i32; 2]>,
    pub normal_unmounted: bool,
}

fn invalid() -> AppError {
    AppError::new("Unverified native folder session; preserve its broker and journal.")
}

pub(super) fn boot() -> AppResult<[i64; 2]> {
    let mut value = std::mem::MaybeUninit::<libc::timespec>::uninit();
    let mut size = std::mem::size_of::<libc::timespec>();
    let mut mib = [libc::CTL_KERN, libc::KERN_BOOTTIME];
    if unsafe { libc::sysctl(mib.as_mut_ptr(), 2, value.as_mut_ptr().cast(), &mut size, std::ptr::null_mut(), 0) } != 0
        || size != std::mem::size_of::<libc::timespec>() { return Err(invalid()); }
    let value = unsafe { value.assume_init() };
    if value.tv_sec <= 0 || !(0..1_000_000_000).contains(&value.tv_nsec) { return Err(invalid()); }
    Ok([value.tv_sec, value.tv_nsec])
}

impl Lease {
    pub fn new(owner: Owner, underlay: Identity) -> AppResult<Self> {
        let value = Self { protocol: 1, uid: owner.uid, gid: owner.gid, boot: boot()?,
            state: PathBuf::from(format!("/var/run/ldf-{}-{:x}", std::process::id(), nonce())),
            underlay, fsid: None, normal_unmounted: false };
        value.validate()?;
        Ok(value)
    }

    pub fn validate(&self) -> AppResult<()> {
        let text = self.state.to_str().ok_or_else(invalid)?;
        let suffix = text.strip_prefix("/var/run/ldf-").ok_or_else(invalid)?;
        if self.protocol != 1 || self.uid == 0 || self.uid > i32::MAX as u32
            || self.gid == 0 || self.gid > i32::MAX as u32
            || self.boot[0] <= 0 || !(0..1_000_000_000).contains(&self.boot[1])
            || text.len() > 60 || suffix.is_empty()
            || !suffix.bytes().all(|b| b.is_ascii_lowercase() || b.is_ascii_digit() || b == b'-')
            || (self.normal_unmounted && self.fsid.is_none()) { return Err(invalid()); }
        Ok(())
    }

    pub fn current_boot(&self) -> AppResult<bool> { Ok(self.boot == boot()?) }
}

pub(super) fn schema(session: &Session) -> AppResult<u32> {
    match &session.dragonfly {
        Some(lease) => {
            lease.validate()?;
            if !is_folder(session.backend) || session.readonly || session.fence.is_some() { return Err(invalid()); }
            Ok(NATIVE_SCHEMA)
        }
        None => Ok(SCHEMA),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn native_lease_binds_boot_owner_state_and_unmount_phase() {
        assert_eq!(boot().unwrap(), boot().unwrap());
        let mut lease = Lease::new(Owner { uid: 1300, gid: 1300 }, Identity { device: 1, inode: 2 }).unwrap();
        assert!(lease.current_boot().unwrap());
        lease.normal_unmounted = true;
        assert!(lease.validate().is_err());
        lease.fsid = Some([1, 2]);
        assert!(lease.validate().is_ok());
        lease.uid = 0;
        assert!(lease.validate().is_err());
        lease.uid = 1300;
        for path in ["/tmp/ldf-other", "/var/run/ldf-", "/var/run/ldf-a/../other"] {
            lease.state = path.into();
            assert!(lease.validate().is_err());
        }
    }
}
