/* SPDX-License-Identifier: MIT
 * Private integration in the real external worker. Only channel3/source4 are
 * inherited. No source reopen, status-file authority or public launch route.
 */
#ifndef LURKER_FREEBSD_LKL_GUARDIAN_WORKER_H
#define LURKER_FREEBSD_LKL_GUARDIAN_WORKER_H
#include "guardian-native.h"
#include <sha256.h>
#include <stdio.h>
#include <pthread.h>
#include <stdatomic.h>
#include <pwd.h>
#include <grp.h>

struct lfbw_executable {char path[PATH_MAX];int fd;uint8_t sha256[32];};
static inline int lfbw_self(struct lfbw_executable *out) {
    int mib[4]={CTL_KERN,KERN_PROC,KERN_PROC_PATHNAME,-1};
    size_t length=sizeof(out->path);struct stat before,after;
    memset(out,0,sizeof(*out));out->fd=-1;
    if(sysctl(mib,4,out->path,&length,NULL,0)<0 || !length ||
        length>sizeof(out->path) || !memchr(out->path,0,length))return -1;
    char canonical[PATH_MAX];
    if(!realpath(out->path,canonical) || strcmp(canonical,out->path)) {errno=EPERM;return -1;}
    out->fd=open(out->path,O_RDONLY|O_NOFOLLOW|O_CLOEXEC);
    if(out->fd<0 || fstat(out->fd,&before)<0)return -1;
    if(!S_ISREG(before.st_mode) || !(before.st_mode&0111) || (before.st_mode&0022) ||
        (before.st_uid!=getuid() && before.st_uid!=0) ||
        (!geteuid() && lfbg_root_executable(out->path)<0)) {errno=EPERM;return -1;}
    char hex[65];
    if(!SHA256_Fd(out->fd,hex) || fstat(out->fd,&after)<0)return -1;
    if(before.st_dev!=after.st_dev || before.st_ino!=after.st_ino ||
        before.st_size!=after.st_size || before.st_mode!=after.st_mode ||
        before.st_uid!=after.st_uid || before.st_gid!=after.st_gid ||
        memcmp(&before.st_mtim,&after.st_mtim,sizeof(before.st_mtim)) ||
        memcmp(&before.st_ctim,&after.st_ctim,sizeof(before.st_ctim))) {errno=ESTALE;return -1;}
    for(unsigned i=0;i<32;++i){unsigned byte;if(sscanf(hex+2*i,"%2x",&byte)!=1){errno=EPROTO;return -1;}out->sha256[i]=(uint8_t)byte;}
    return 0;
}
static inline uint32_t lfbw_filesystem(const char *type) {
    return !type?0:!strcmp(type,"xfs")?2:!strcmp(type,"btrfs")?3:0;
}
static inline int lfbw_uid(const char *text,uid_t *out) {
    if(!text || !*text || strlen(text)>10){errno=EINVAL;return -1;}
    for(const char *p=text;*p;++p)if(*p<'0' || *p>'9'){errno=EINVAL;return -1;}
    errno=0;char *end;unsigned long long value=strtoull(text,&end,10);
    if(errno || *end || !value || value>UINT32_MAX || (uid_t)value==(uid_t)-1) {errno=EINVAL;return -1;}
    *out=(uid_t)value;return 0;
}
/* First privileged-worker operation: seal inherited3/4, verify the root-owned
 * image, resolve groups through the native account service, remove account
 * lookup descriptors, and drop all real/effective/saved IDs before BIND/LKL.
 * No caller-supplied GID, group vector, executable or environment is accepted.
 */
static inline int lfbw_drop_native(const char *uid_text,int native_mount) {
    uid_t uid;
    if(getuid()!=0 || geteuid()!=0 || getgid()!=getegid() || lfbw_uid(uid_text,&uid)<0 ||
        lfbg_worker_fds_prepare_native(native_mount)<0)return -1;
    errno=0;if(fcntl(native_mount?6:5,F_GETFD)>=0 || errno!=EBADF){errno=EPERM;return -1;}
    struct lfbw_executable self;
    if(lfbw_self(&self)<0 || close(self.fd)<0)return -1;
    struct passwd pw,*found=NULL;size_t size=16384;char *buffer=NULL;
    for(;;) {
        buffer=malloc(size);if(!buffer)return -1;
        int rc=getpwuid_r(uid,&pw,buffer,size,&found);
        if(rc==ERANGE && size<1024*1024){free(buffer);size*=2;continue;}
        if(rc || !found || pw.pw_uid!=uid || pw.pw_gid==(gid_t)-1 ||
            !pw.pw_name || !*pw.pw_name || strlen(pw.pw_name)>=256) {
            free(buffer);errno=rc?rc:ENOENT;return -1;
        }
        break;
    }
    char name[256];memcpy(name,pw.pw_name,strlen(pw.pw_name)+1);gid_t gid=pw.pw_gid;free(buffer);
    if(initgroups(name,gid)<0)return -1;
    endpwent();endgrent();
    closefrom(native_mount?6:5); /* no account/service descriptor may reach the engine */
    if(setresgid(gid,gid,gid)<0 || setresuid(uid,uid,uid)<0)return -1;
    uid_t real,effective,saved;gid_t real_group,effective_group,saved_group;
    if(getresuid(&real,&effective,&saved)<0 || getresgid(&real_group,&effective_group,&saved_group)<0 ||
        real!=uid || effective!=uid || saved!=uid || real_group!=gid || effective_group!=gid || saved_group!=gid) {
        errno=EPERM;return -1;
    }
    gid_t groups[1024];int count=getgroups(1024,groups),primary=0;
    if(count<=0 || count>1024){errno=EPERM;return -1;}
    for(int i=0;i<count;++i)if(groups[i]==gid)primary=1;
    if(!primary){errno=EPERM;return -1;}
    return 0;
}
static inline int lfbw_drop(const char *uid_text) {return lfbw_drop_native(uid_text,0);}
struct lfbw_worker {
    int active,ready,error_sent,source_taken;
    int native_mount,mount_requested,mount_acknowledged;
    atomic_int sticky_error;
    uint64_t completed;
    struct lfg_message identity;
    struct lfg_message mount_request;
    struct lfbg_stream progress;
    struct lfbn_watch native;
    pthread_mutex_t lock;
};
static struct lfbw_worker lfbw={.lock=PTHREAD_MUTEX_INITIALIZER};
static inline void lfbw_latch(int error) {
    int absent=0,value=error>0 && error<=INT32_MAX?error:EIO;
    atomic_compare_exchange_strong(&lfbw.sticky_error,&absent,value);
}
static inline int lfbw_bind(const char *source,const char *target,const char *type) {
    if(!getuid() || getuid()!=geteuid() || getgid()!=getegid() || !lfbw_filesystem(type) ||
        lfbg_worker_fds_prepare_native(lfbw.native_mount)<0)return -1;
    errno=0;if(fcntl(lfbw.native_mount?6:5,F_GETFD)>=0 || errno!=EBADF){errno=EPERM;return -1;}
    struct lfbg_process guardian,own;struct lfbw_executable executable;
    if(lfbg_process_capture(getppid(),&guardian)<0 ||
        lfbg_process_capture(getpid(),&own)<0 || lfbw_self(&executable)<0)return -1;
    struct lfbg_source held;struct stat named,metadata;
    int error=0,rc=-1;struct lfg_message m;int64_t deadline;
    if(lfbg_source_capture(4,&held)<0 || fstat(4,&metadata)<0 || lstat(source,&named)<0 ||
        metadata.st_dev!=named.st_dev || metadata.st_ino!=named.st_ino ||
        lfbn_init(&lfbw.native,target,source)<0 ||
        lfbg_stream_init(&lfbw.progress,3,&guardian,LFBG_PUBLIC_LIVE)<0 ||
        lfbg_deadline(5000,&deadline)<0 || lfbg_receive_until(&lfbw.progress,&m,deadline)!=1)goto done;
    if(held.kind==LFG_SOURCE_REGULAR) {
        if(lfbw.native_mount || guardian.real_uid!=getuid() || guardian.effective_uid!=getuid() ||
            lfbg_private_regular(4,NULL)<0 || flock(4,LOCK_EX|LOCK_NB)<0)goto done;
    } else if(held.kind!=LFG_SOURCE_CHAR_PROVIDER || guardian.real_uid || guardian.effective_uid ||
        metadata.st_uid || (metadata.st_mode&0022) || held.logical_sector!=512 || held.physical_sector) {
        errno=EPERM;goto done;
    }
    uint8_t boot[16];lfbg_process_boot_bytes(&own,boot);
    if(m.kind!=LFG_BIND || m.state!=LFG_STARTING || m.sequence!=1 ||
        m.required_checks!=LFG_C_ALL || m.completed_checks || m.flags || m.error ||
        m.latched_error || m.error_stage || m.wait_kind || m.uid!=getuid() ||
        m.filesystem!=lfbw_filesystem(type) || m.guardian_pid!=guardian.pid ||
        m.guardian_birth_sec!=guardian.birth_sec || m.guardian_birth_usec!=guardian.birth_usec ||
        m.worker_pid!=own.pid || m.worker_birth_sec!=own.birth_sec || m.worker_birth_usec!=own.birth_usec ||
        memcmp(m.boot_id,boot,sizeof(boot)) || memcmp(m.component_sha256,executable.sha256,32) ||
        m.source_dev!=held.device || m.source_ino!=held.inode || m.source_size!=held.bytes ||
        m.source_kind!=held.kind || m.source_rdev!=held.rdev ||
        m.source_logical_sector!=held.logical_sector || m.source_physical_sector!=held.physical_sector ||
        m.native_id[0] || m.native_id[1] ||
        m.native_id[2]!=(uint64_t)lfbw.native.underlay.st_dev ||
        m.native_id[3]!=(uint64_t)lfbw.native.underlay.st_ino ||
        (fcntl(4,F_GETFL)&(O_ACCMODE|O_APPEND))!=O_RDWR) {
        errno=ESTALE;goto done;
    }
    if(lfbw.native_mount){lfbw.native.mount_owner=0;lfbw.native.require_nosuid=1;}
    lfbw.identity=m;lfbw.active=1;rc=0;
done:
    error=errno;
    if(close(executable.fd)<0 && !rc){error=errno;rc=-1;}
    errno=error;return rc;
}
static inline int lfbw_send_locked(uint16_t kind,uint16_t state) {
    if(lfbw.identity.sequence==UINT64_MAX){lfbw_latch(EOVERFLOW);return -1;}
    struct lfg_message m=lfbw.identity;
    m.kind=kind;m.state=state;m.sequence=++lfbw.identity.sequence;m.completed_checks=lfbw.completed;
    if(kind==LFG_ERROR)m.error=m.latched_error=(uint32_t)lfbw.sticky_error;
    int64_t deadline;
    if(lfbg_deadline(2000,&deadline)<0 || lfbg_send_until(&lfbw.progress,&m,deadline)<0) {
        lfbw_latch(errno);return -1;
    }
    return 0;
}
/* Private native bootstrap uses existing v2 kinds, not a public mount RPC.
 * HELLO requests the fixed root mount operation only after LKL/constructors.
 * Its authenticated STARTING reply means the guardian obtained its own helper
 * wait0. Worker wait fields remain unknown: the filesystem worker is alive.
 */
static inline int lfbw_mount_match(const struct lfg_message *request,const struct lfg_message *reply) {
    if(!request || !reply || lfg_validate(request)!=LFG_OK || lfg_validate(reply)!=LFG_OK ||
        request->kind!=LFG_HELLO || request->state!=LFG_REQUEST || request->sequence!=2 ||
        !lfg_full_binding(request) || !request->uid || request->source_kind!=LFG_SOURCE_CHAR_PROVIDER ||
        request->source_logical_sector!=512 || request->source_physical_sector ||
        reply->kind!=LFG_REPLY || reply->state!=LFG_STARTING || reply->sequence!=request->sequence ||
        request->flags || request->error || request->latched_error || request->error_stage ||
        request->completed_checks || request->wait_kind || request->wait_value ||
        request->required_checks!=LFG_C_ALL || request->native_id[0] || request->native_id[1] ||
        !request->native_id[2] || !request->native_id[3] ||
        reply->flags || reply->error || reply->latched_error || reply->error_stage ||
        reply->completed_checks || reply->wait_kind || reply->wait_value ||
        !lfg_same_binding(request,reply) ||
        memcmp(request->native_id,reply->native_id,sizeof(request->native_id)) ||
        memcmp(request->request_nonce,reply->request_nonce,sizeof(request->request_nonce))) {
        errno=ESTALE;return -1;
    }
    return 0;
}
static inline int lfbw_request_native_mount(void) {
    if(!lfbw.active || !lfbw.native_mount){errno=EPERM;return -1;}
    int e=pthread_mutex_lock(&lfbw.lock);if(e){lfbw_latch(e);return -1;}
    int rc=-1;int64_t deadline;
    if(!lfbw.sticky_error && !lfbw.ready && !lfbw.mount_requested && lfbw.identity.sequence==1) {
        struct lfg_message request=lfbw.identity;
        request.kind=LFG_HELLO;request.state=LFG_REQUEST;request.sequence=++lfbw.identity.sequence;
        arc4random_buf(request.request_nonce,sizeof(request.request_nonce));
        if(lfbg_deadline(2000,&deadline)==0 && lfbg_send_until(&lfbw.progress,&request,deadline)==0) {
            lfbw.mount_request=request;lfbw.mount_requested=1;rc=0;
        }
    }
    if(rc)lfbw_latch(errno?errno:EPROTO);
    if(pthread_mutex_unlock(&lfbw.lock)){lfbw_latch(EIO);rc=-1;}
    return rc;
}
static inline int lfbw_await_native_mount(void) {
    if(!lfbw.active || !lfbw.native_mount){errno=EPERM;return -1;}
    int e=pthread_mutex_lock(&lfbw.lock);if(e){lfbw_latch(e);return -1;}
    struct lfg_message reply;int64_t deadline;int rc=-1;
    if(!lfbw.sticky_error && lfbw.mount_requested &&
        lfbg_deadline(30000,&deadline)==0 && lfbg_receive_until(&lfbw.progress,&reply,deadline)==1 &&
        lfbw_mount_match(&lfbw.mount_request,&reply)==0){lfbw.mount_acknowledged=1;rc=0;}
    if(rc)lfbw_latch(errno?errno:EPROTO);
    if(pthread_mutex_unlock(&lfbw.lock)){lfbw_latch(EIO);rc=-1;}
    return rc;
}
static inline void lfbw_fail(int error) {
    if(!lfbw.active)return;
    int e=pthread_mutex_lock(&lfbw.lock);if(e){lfbw_latch(e);return;}
    lfbw_latch(error);
    if(!lfbw.error_sent){lfbw.error_sent=1;(void)lfbw_send_locked(LFG_ERROR,LFG_RETAINED);}
    if(pthread_mutex_unlock(&lfbw.lock))lfbw_latch(EIO);
}
static inline int lfbw_ready(void) {
    if(!lfbw.active)return 0;
    int e=pthread_mutex_lock(&lfbw.lock);if(e){lfbw_latch(e);return -1;}
    int rc=-1;
    if(!lfbw.sticky_error && !lfbw.ready && (!lfbw.native_mount || lfbw.mount_acknowledged) &&
        lfbn_capture(&lfbw.native)==0) {
        lfbw.identity.native_id[0]=(uint32_t)lfbw.native.mount.f_fsid.val[0];
        lfbw.identity.native_id[1]=(uint32_t)lfbw.native.mount.f_fsid.val[1];
        rc=lfbw_send_locked(LFG_READY,LFG_RUNNING);if(!rc)lfbw.ready=1;
    }
    if(pthread_mutex_unlock(&lfbw.lock)){lfbw_latch(EIO);rc=-1;}
    return rc;
}
static inline void lfbw_complete(uint64_t checks) {
    if(lfbw.active)lfbw.completed|=checks&LFG_C_ALL;
}
static inline int lfbw_finish(int code) {
    if(!lfbw.active)return code;
    if(lfbn_close(&lfbw.native)<0)lfbw_fail(errno);
    if(!lfbw.source_taken && close(4)<0)lfbw_fail(errno);
    if(code || !lfbw.ready || lfbw.completed!=LFG_C_ALL)lfbw_fail(code?EIO:EPROTO);
    if(!lfbw.sticky_error && lfbw_send_locked(LFG_DRAINED,LFG_WORKER_DRAINED)<0)code=1;
    if(close(3)<0)code=1;
    return code || lfbw.sticky_error?1:0;
}
#endif
