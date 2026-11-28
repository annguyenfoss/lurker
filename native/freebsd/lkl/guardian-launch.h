/* SPDX-License-Identifier: MIT
 * Standalone native guardian composition for regular and trusted GELI pilots.
 * No LKL operation occurs here. The real worker inherits only channel3/source4.
 * Root keeps provider/status custody; the real worker drops to its caller.
 * Product Session/Registry integration remains a separate admission gate.
 */
#ifndef LURKER_FREEBSD_LKL_GUARDIAN_LAUNCH_H
#define LURKER_FREEBSD_LKL_GUARDIAN_LAUNCH_H
#include "guardian-worker.h"

static void lfbd_signal(int number){(void)number;}
static inline int lfbd_hold(const char *stage) {
    fprintf(stderr,"guardian launch retained at %s errno=%d; no automatic source release\n",stage,errno);
    for(;;)sleep(1);
}
static inline int lfbd_root_directory(const char *path) {
    char current[PATH_MAX];if(strlen(path)>=sizeof(current)){errno=ENAMETOOLONG;return -1;}
    memcpy(current,path,strlen(path)+1);
    for(;;) {
        struct stat metadata;
        if(lstat(current,&metadata)<0)return -1;
        if(!S_ISDIR(metadata.st_mode) || metadata.st_uid || (metadata.st_mode&0022)) {errno=EPERM;return -1;}
        if(!strcmp(current,"/"))return 0;
        char *slash=strrchr(current,'/');if(!slash){errno=EINVAL;return -1;}
        if(slash==current)current[1]=0;else *slash=0;
    }
}
/* Syntax is only the first fence. Realpath, root-owned native character-node
 * identity, exact 512-byte geometry and held descriptor checks still follow.
 * Raw md providers are the documented private VeraCrypt vnode transport;
 * .eli providers include the core's separately inspected physical GEOM path. */
static inline int lfbd_provider_path(const char *path) {
    if(strncmp(path,"/dev/",5)){errno=EPERM;return -1;}
    const char *name=path+5;size_t length=strlen(name);
    if(length>4 && length<=255 && !strcmp(name+length-4,".eli") &&
        name[0]!='.' && name[0]!='-') {
        for(size_t i=0;i<length-4;++i) {
            unsigned char c=(unsigned char)name[i];
            if(!((c>='a'&&c<='z')||(c>='A'&&c<='Z')||(c>='0'&&c<='9')||
                c=='_'||c=='-'||c=='.')){errno=EPERM;return -1;}
        }
        return 0;
    }
    if(strncmp(name,"md",2)){errno=EPERM;return -1;}
    const char *unit=name+2,*p=unit;
    if(!*p || (*p=='0' && p[1])){errno=EPERM;return -1;}
    unsigned long number=0;
    while(*p>='0' && *p<='9') {
        number=number*10+(unsigned)(*p++-'0');
        if(number>INT_MAX){errno=EPERM;return -1;}
    }
    if(*p){errno=EPERM;return -1;}
    return 0;
}
/* A privileged pathname mount needs stable, non-user-writable ancestry. The
 * caller owns only the empty leaf; it cannot rename that leaf through its
 * root-controlled parent while the native helper resolves the pathname. */
static inline int lfbd_target_parent(const char *path) {
    char canonical[PATH_MAX],parent[PATH_MAX];
    if(!realpath(path,canonical) || strcmp(path,canonical)){errno=EPERM;return -1;}
    memcpy(parent,canonical,strlen(canonical)+1);
    char *slash=strrchr(parent,'/');if(!slash){errno=EINVAL;return -1;}
    if(slash==parent)parent[1]=0;else *slash=0;
    return lfbd_root_directory(parent);
}
struct lfbd_native_mount {
    struct lfbs_service *service;
    struct lfbn_watch *watch;
    pid_t helper;
    int requested,wait_valid,wait_status,acknowledged;
    struct lfg_message request;
};
static inline int lfbd_mount_bootstrap(void *opaque,const struct lfg_message *request) {
    struct lfbd_native_mount *mount=opaque;
    struct lfbs_service *s=mount->service;struct lfgr_guardian *g=&s->guardian;
    struct lfg_message ack=*request;ack.kind=LFG_REPLY;ack.state=LFG_STARTING;
    if(getuid()!=0 || geteuid()!=0 || !s->binding.root_provider ||
        mount->requested || g->ready || g->drained || g->wait_valid || g->sticky_error ||
        lfbw_mount_match(request,&ack)<0 || !lfg_same_binding(&g->identity,request) ||
        memcmp(g->identity.native_id,request->native_id,sizeof(request->native_id)) ||
        lfbg_native_fuse_fd(s->binding.native_fuse_fd)<0 ||
        lfbd_target_parent(mount->watch->target)<0 ||
        lfbg_root_executable("/sbin/mount_fusefs")<0) {errno=EPERM;return -1;}
    char options[MNAMELEN+64];
    if(snprintf(options,sizeof(options),"rw,nosuid,emptydir,allow_other,fsname=%s",mount->watch->source)>=(int)sizeof(options)) {
        errno=ENAMETOOLONG;return -1;
    }
    char *argv[]={"/sbin/mount_fusefs","-S","-o",options,"3",mount->watch->target,NULL};
    char *environment[]={"PATH=/sbin:/bin:/usr/sbin:/usr/bin","LANG=C","LC_ALL=C",NULL};
    posix_spawn_file_actions_t actions;
    int rc=posix_spawn_file_actions_init(&actions),error=rc;
    if(rc){errno=rc;return -1;}
    mount->requested=1;mount->request=*request;mount->helper=-1;
    if(!(error=posix_spawn_file_actions_adddup2(&actions,s->binding.native_fuse_fd,3)) &&
        !(error=posix_spawn_file_actions_addclosefrom_np(&actions,4)))
        error=posix_spawn(&mount->helper,argv[0],&actions,NULL,argv,environment);
    rc=posix_spawn_file_actions_destroy(&actions);if(rc && !error)error=rc;
    if(error){errno=error;return -1;}
    fprintf(stderr,"root native mount helper pid=%ld; worker remains uid=%u\n",(long)mount->helper,s->worker.real_uid);
    return 0;
}
static inline void lfbd_mount_poll(struct lfbd_native_mount *mount) {
    if(!mount->requested || mount->acknowledged || mount->helper<=0)return;
    struct lfbs_service *s=mount->service;struct lfgr_guardian *g=&s->guardian;
    if(!mount->wait_valid) {
        pid_t result=waitpid(mount->helper,&mount->wait_status,WNOHANG);
        if(!result || (result<0 && errno==EINTR))return;
        if(result!=mount->helper){lfgr_fail(g,errno?errno:ECHILD,LFGR_S_READY);return;}
        mount->wait_valid=1;
        fprintf(stderr,"root native mount helper pid=%ld owned wait=%d\n",(long)mount->helper,mount->wait_status);
    }
    if(!WIFEXITED(mount->wait_status) || WEXITSTATUS(mount->wait_status)) {
        lfgr_fail(g,EIO,LFGR_S_READY);return;
    }
    if(g->sticky_error)return;
    int ready=lfbn_capture(mount->watch);
    if(ready==LFGR_BUSY)return;
    if(ready<0){lfgr_fail(g,errno?errno:EIO,LFGR_S_READY);return;}
    struct lfg_message ack=mount->request;ack.kind=LFG_REPLY;ack.state=LFG_STARTING;
    int64_t deadline;
    if(lfbg_deadline(2000,&deadline)<0 || lfbg_send_until(&s->progress,&ack,deadline)<0) {
        lfgr_fail(g,errno?errno:EIO,LFGR_S_READY);return;
    }
    mount->acknowledged=1;
}
static inline int lfbd_mount_ready(void *opaque,const struct lfg_message *expected,
                                  const struct lfg_message *observed) {
    struct lfbd_native_mount *mount=opaque;
    if(!mount->requested || !mount->wait_valid || !mount->acknowledged ||
        !WIFEXITED(mount->wait_status) || WEXITSTATUS(mount->wait_status)) {errno=EPROTO;return -1;}
    return lfbn_ready(mount->watch,expected,observed);
}
static inline int lfbd_mount_absent(void *opaque,const struct lfg_message *identity) {
    struct lfbd_native_mount *mount=opaque;
    if(!mount->wait_valid || !mount->acknowledged || !WIFEXITED(mount->wait_status) ||
        WEXITSTATUS(mount->wait_status)) {errno=EPROTO;return -1;}
    return lfbn_absent(mount->watch,identity);
}
static inline int lfbd_main_owned(const char *directory,const char *source_path,
                           const char *target,const char *type,uid_t caller,int provider,int native_mount) {
    if(getuid()!=geteuid() || getgid()!=getegid() || !caller || !lfbw_filesystem(type) ||
        (native_mount && !provider) || (provider ? getuid()!=0 : getuid()==0 || caller!=getuid())) {
        errno=EPERM;return 1;
    }
    struct sigaction action={0};action.sa_handler=lfbd_signal;sigemptyset(&action.sa_mask);
    if(sigaction(SIGTERM,&action,NULL)<0 || sigaction(SIGINT,&action,NULL)<0 ||
        sigaction(SIGHUP,&action,NULL)<0)return 1;
    struct lfbw_executable executable;
    if(lfbw_self(&executable)<0)return 1;
    char canonical[PATH_MAX],private_path[PATH_MAX];
    if(!realpath(source_path,canonical) || strcmp(canonical,source_path) ||
        !realpath(directory,private_path) || strcmp(directory,private_path))return 1;
    if(provider && (lfbd_provider_path(source_path)<0 || lfbd_root_directory(directory)<0))return 1;
    if(native_mount && lfbd_target_parent(target)<0)return 1;
    int dir=open(directory,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    struct stat private_stat;
    if(dir<0 || fstat(dir,&private_stat)<0 || private_stat.st_uid!=getuid() ||
        (private_stat.st_mode&07777)!=0700)return 1;
    int source=open(source_path,O_RDWR|O_NOFOLLOW|O_CLOEXEC);
    int status=openat(dir,"status",O_RDWR|O_CREAT|O_EXCL|O_NOFOLLOW|O_CLOEXEC,0600);
    int log=openat(dir,"worker.log",O_WRONLY|O_CREAT|O_EXCL|O_NOFOLLOW|O_CLOEXEC,0600);
    struct lfbs_binding policy={.guardian_uid=getuid(),.payload_uid=caller,.root_provider=provider};
    struct stat source_stat;struct lfbg_source captured;
    if(source<3 || status<3 || log<3 || lfbs_source_metadata(&policy,source,&source_stat)<0 ||
        lfbg_source_capture(source,&captured)<0 ||
        (provider && (captured.kind!=LFG_SOURCE_CHAR_PROVIDER || captured.logical_sector!=512 || captured.physical_sector)) ||
        lfbg_private_regular(status,NULL)<0 || lfbg_private_regular(log,NULL)<0 ||
        fsync(dir)<0 || close(dir)<0)return 1;
    struct lfbn_watch watch;
    if(lfbn_init_owner(&watch,target,source_path,caller)<0 || lfbn_before(&watch)!=0)return 1;
    int native_fuse=-1;
    if(native_mount) {
        native_fuse=open("/dev/fuse",O_RDWR|O_CLOEXEC|O_NOFOLLOW);
        if(native_fuse<3 || lfbg_native_fuse_fd(native_fuse)<0)return 1;
        watch.mount_owner=0;watch.require_nosuid=1;
    }
    int pair[2];
    if(socketpair(AF_LOCAL,SOCK_STREAM|SOCK_CLOEXEC,0,pair)<0 ||
        lfbg_enable_credentials(pair[0])<0 || lfbg_enable_credentials(pair[1])<0)return 1;
    char caller_text[32];snprintf(caller_text,sizeof(caller_text),"%u",(unsigned)caller);
    char *argv[]={executable.path,native_mount?"--worker-root-v3":provider?"--worker-root-v2":"--worker-v2",canonical,
                  (char *)target,(char *)type,provider?caller_text:NULL,NULL};
    char *environment[]={"PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin","LANG=C","LC_ALL=C",NULL};
    struct lfbg_spawn_inputs input={executable.path,argv,environment,pair[1],source,status,log};
    pid_t child;int spawned=lfbg_spawn_worker_native(&input,native_fuse,&child);
    if(spawned==LFBG_SPAWN_FAILED)return 1;
    if(spawned!=LFBG_SPAWN_STARTED || close(pair[1])<0 || close(log)<0)return lfbd_hold("spawn");
    struct lfbg_process owner,worker;struct lfbg_source held;struct lfbg_status_identity lease;
    int64_t start,now;
    if(lfbg_now_ms(&start)<0)return lfbd_hold("clock");
    for(;;) {
        if(lfbg_process_capture(child,&worker)<0)return lfbd_hold("worker-identity");
        if(worker.real_uid==caller && worker.effective_uid==caller)break;
        if(lfbg_now_ms(&now)<0 || now-start>=5000)return lfbd_hold("credential-transition");
        usleep(1000);
    }
    if(lfbg_process_capture(getpid(),&owner)<0 ||
        lfbg_source_capture(source,&held)<0 || lfbg_status_capture(status,&lease)<0)return lfbd_hold("identity");
    struct lfg_message bind={0};
    bind.kind=LFG_BIND;bind.state=LFG_STARTING;bind.source_kind=held.kind;
    bind.filesystem=lfbw_filesystem(type);bind.required_checks=LFG_C_ALL;bind.sequence=1;bind.uid=caller;
    bind.guardian_pid=owner.pid;bind.guardian_birth_sec=owner.birth_sec;bind.guardian_birth_usec=owner.birth_usec;
    bind.worker_pid=worker.pid;bind.worker_birth_sec=worker.birth_sec;bind.worker_birth_usec=worker.birth_usec;
    lfbg_process_boot_bytes(&owner,bind.boot_id);
    arc4random_buf(bind.session_nonce,sizeof(bind.session_nonce));
    arc4random_buf(bind.request_nonce,sizeof(bind.request_nonce));
    memcpy(bind.component_sha256,executable.sha256,32);
    bind.source_dev=held.device;bind.source_ino=held.inode;bind.source_size=held.bytes;
    bind.source_rdev=held.rdev;bind.source_logical_sector=held.logical_sector;
    bind.source_physical_sector=held.physical_sector;
    bind.status_dev=lease.device;bind.status_ino=lease.inode;
    bind.native_id[2]=watch.underlay.st_dev;bind.native_id[3]=watch.underlay.st_ino;
    struct lfbs_service service;
    struct lfbd_native_mount mount_state={.service=&service,.watch=&watch,.helper=-1};
    struct lfbs_native native={native_mount?(void *)&mount_state:(void *)&watch,
        watch.underlay.st_dev,watch.underlay.st_ino,
        native_mount?lfbd_mount_ready:lfbn_ready,native_mount?lfbd_mount_absent:lfbn_absent};
    int begin=lfbs_begin_owned(&service,&bind,child,&source,&status,&pair[0],directory,&native,provider);
    if(begin==LFBS_NOT_TRANSFERRED)return lfbd_hold("service-transfer");
    if(native_mount) {
        service.binding.native_fuse_fd=native_fuse;native_fuse=-1;
        service.native_bootstrap=lfbd_mount_bootstrap;service.native_bootstrap_context=&mount_state;
    }
    service.terminal_executable_fd=executable.fd;executable.fd=-1;service.terminal_retire=1;
    fprintf(stderr,"guardian native bootstrap pid=%ld worker=%ld retained=%d\n",(long)getpid(),(long)child,begin==LFBS_RETAINED);
    while(!service.terminal_done) {
        if(native_mount)lfbd_mount_poll(&mount_state);
        (void)lfbs_step(&service,50);
    }
    int error=service.terminal_error;
    if(lfbn_close(&watch)<0 && !error)error=errno?errno:EIO;
    return error?1:0;
}
static inline int lfbd_main(const char *directory,const char *source_path,const char *target,const char *type) {
    return lfbd_main_owned(directory,source_path,target,type,getuid(),0,0);
}
static inline int lfbd_main_provider(const char *directory,const char *source_path,
                                     const char *target,const char *type,const char *uid_text) {
    uid_t caller;if(lfbw_uid(uid_text,&caller)<0)return 1;
    return lfbd_main_owned(directory,source_path,target,type,caller,1,0);
}
static inline int lfbd_main_native(const char *directory,const char *source_path,
                                   const char *target,const char *type,const char *uid_text) {
    uid_t caller;if(lfbw_uid(uid_text,&caller)<0)return 1;
    return lfbd_main_owned(directory,source_path,target,type,caller,1,1);
}

/* The regular pilot reads a private status record only as discovery context.
 * Every result still requires live native peer/binding/nonce validation. RETIRE
 * additionally requires the terminal handshake and native exit0. Production
 * core will persist independent source/status/boot/component identities before
 * launch; this pilot entry does not supply root/provider product admission.
 */
/* A product close uses independently persisted RUNNING context, not whichever
 * status frame happens to be visible now. Progress and per-request nonces can
 * change; the full immutable binding and all four native IDs cannot. */
static inline int lfbd_expected_match(const struct lfg_message *expected,
                                      const struct lfg_message *current) {
    if(!expected || !current || lfg_validate(expected)!=LFG_OK || lfg_validate(current)!=LFG_OK ||
        expected->kind!=LFG_REPLY || expected->state!=LFG_RUNNING ||
        expected->flags || expected->error || expected->latched_error || expected->error_stage ||
        expected->completed_checks || expected->wait_kind || expected->wait_value ||
        expected->required_checks!=LFG_C_ALL ||
        (!expected->native_id[0] && !expected->native_id[1]) ||
        !expected->native_id[2] || !expected->native_id[3] ||
        !lfg_same_binding(expected,current) ||
        memcmp(expected->native_id,current->native_id,sizeof(expected->native_id))) {
        errno=ESTALE;return -1;
    }
    return 0;
}
/* Read exactly one frame followed by EOF, bounded even if a broken helper keeps
 * stdin open. Never echo the nonce-bearing context or accept a trailing frame. */
static inline int lfbd_read_expected(int fd,struct lfg_message *out) {
    uint8_t bytes[LFG_FRAME_SIZE+1];size_t used=0;int64_t deadline,now;
    if(!out || lfbg_deadline(5000,&deadline)<0)return -1;
    for(;;) {
        if(lfbg_now_ms(&now)<0)return -1;
        if(now>=deadline){errno=ETIMEDOUT;return -1;}
        struct pollfd input={.fd=fd,.events=POLLIN};
        int ready=poll(&input,1,(int)(deadline-now));
        if(ready<0 && errno==EINTR)continue;
        if(ready<0)return -1;
        if(!ready){errno=ETIMEDOUT;return -1;}
        ssize_t n=read(fd,bytes+used,sizeof(bytes)-used);
        if(n<0 && errno==EINTR)continue;
        if(n<0)return -1;
        if(!n)break;
        used+=(size_t)n;
        if(used> LFG_FRAME_SIZE){errno=EPROTO;return -1;}
    }
    struct lfg_message expected;
    if(lfg_decode(&expected,bytes,used)!=LFG_OK || lfbd_expected_match(&expected,&expected)<0) {
        errno=EPROTO;return -1;
    }
    *out=expected;return 0;
}
static inline int lfbd_rpc_bound(const char *directory,const char *operation,int provider,
                                 const struct lfg_message *expected) {
    uint32_t kind=!strcmp(operation,"query")?LFG_QUERY:!strcmp(operation,"close")?LFG_CLOSE:
        !strcmp(operation,"retire")?LFG_RETIRE:0;
    if(!kind || getuid()!=geteuid() || getgid()!=getegid() ||
        (provider?getuid()!=0:getuid()==0))return 1;
    char canonical[PATH_MAX];struct stat ds,st,named;
    if(!realpath(directory,canonical) || strcmp(directory,canonical))return 1;
    if(provider && lfbd_root_directory(directory)<0)return 1;
    int dir=open(directory,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    if(dir<0 || fstat(dir,&ds)<0 || ds.st_uid!=getuid() || (ds.st_mode&07777)!=0700)return 1;
    int status=openat(dir,"status",O_RDONLY|O_NOFOLLOW|O_CLOEXEC);
    if(status<0 || fstat(status,&st)<0 || !S_ISREG(st.st_mode) || st.st_uid!=getuid() ||
        st.st_nlink!=1 || (st.st_mode&07777)!=0600 || st.st_size!=LFG_FRAME_SIZE)return 1;
    uint8_t bytes[LFG_FRAME_SIZE];struct lfg_message identity,request,reply;
    if(pread(status,bytes,sizeof(bytes),0)!=sizeof(bytes) ||
        lfg_decode(&identity,bytes,sizeof(bytes))!=LFG_OK ||
        (provider?identity.uid==0 || identity.source_kind!=LFG_SOURCE_CHAR_PROVIDER:
                  identity.uid!=getuid() || identity.source_kind!=LFG_SOURCE_REGULAR) ||
        identity.status_dev!=(uint64_t)st.st_dev || identity.status_ino!=(uint64_t)st.st_ino ||
        fstatat(dir,"status",&named,AT_SYMLINK_NOFOLLOW)<0 ||
        named.st_dev!=st.st_dev || named.st_ino!=st.st_ino)return 1;
    if(expected && lfbd_expected_match(expected,&identity)<0)return 1;
    struct lfbw_executable executable;
    if(lfbw_self(&executable)<0)return 1;
    if(memcmp(executable.sha256,identity.component_sha256,32) || close(executable.fd)<0)return 1;
    struct lfbg_process guardian;uint8_t boot[16];
    if(lfbg_process_capture((pid_t)identity.guardian_pid,&guardian)<0)return 1;
    lfbg_process_boot_bytes(&guardian,boot);
    if(guardian.birth_sec!=identity.guardian_birth_sec || guardian.birth_usec!=identity.guardian_birth_usec ||
        guardian.real_uid!=getuid() || guardian.effective_uid!=getuid() ||
        memcmp(boot,identity.boot_id,16))return 1;
    int fd=socket(AF_LOCAL,SOCK_STREAM|SOCK_CLOEXEC,0);
    if(fd<0)return 1;
    struct sockaddr_un address={.sun_family=AF_LOCAL};
    memcpy(address.sun_path,LFBG_SOCKET_NAME,sizeof(LFBG_SOCKET_NAME));
    address.sun_len=(uint8_t)(offsetof(struct sockaddr_un,sun_path)+sizeof(LFBG_SOCKET_NAME));
    if(connectat(dir,fd,(struct sockaddr *)&address,address.sun_len)<0 || lfbg_enable_credentials(fd)<0)return 1;
    struct lfbg_stream stream;int64_t deadline;
    if(lfbg_stream_init(&stream,fd,&guardian,LFBG_PUBLIC_LIVE)<0 ||
        lfbg_rpc_request(&identity,kind,&request)<0 || lfbg_deadline(5000,&deadline)<0)return 1;
    int rc;
    if(kind==LFG_RETIRE)rc=lfbg_terminal_exchange(&stream,&identity,&request,&reply,deadline);
    else {
        rc=lfbg_send_until(&stream,&request,deadline);
        if(!rc && lfbg_receive_until(&stream,&reply,deadline)!=1)rc=-1;
        if(!rc)rc=lfbg_rpc_match(&identity,&request,&reply);
    }
    int error=errno;
    if(close(fd)<0 && !rc){error=errno;rc=-1;}
    if(close(status)<0 && !rc){error=errno;rc=-1;}
    if(close(dir)<0 && !rc){error=errno;rc=-1;}
    if(rc){fprintf(stderr,"guardian RPC refused errno=%d\n",error);return 1;}
    printf("{\"rpc\":\"%s\",\"verified\":true,\"state\":%u,\"flags\":%u,\"checks\":%llu,"
        "\"error\":%u,\"wait_kind\":%u,\"wait_value\":%u,\"guardian_pid\":%llu,\"worker_pid\":%llu,"
        "\"native_fsid\":[%llu,%llu],\"uid\":%llu,\"sequence\":%llu,\"rpc_uid\":%u,\"guardian_uid\":%u}\n",operation,reply.state,reply.flags,
        (unsigned long long)reply.completed_checks,reply.error,reply.wait_kind,reply.wait_value,
        (unsigned long long)reply.guardian_pid,(unsigned long long)reply.worker_pid,
        (unsigned long long)reply.native_id[0],(unsigned long long)reply.native_id[1],
        (unsigned long long)reply.uid,(unsigned long long)reply.sequence,(unsigned)getuid(),guardian.real_uid);
    return 0;
}
static inline int lfbd_rpc_owned(const char *directory,const char *operation,int provider) {
    return lfbd_rpc_bound(directory,operation,provider,NULL);
}
static inline int lfbd_rpc_persisted(const char *directory,const char *operation) {
    struct lfg_message expected;
    if(getuid()!=0 || geteuid()!=0 || lfbd_read_expected(STDIN_FILENO,&expected)<0)return 1;
    return lfbd_rpc_bound(directory,operation,1,&expected);
}
static inline int lfbd_rpc(const char *directory,const char *operation) {
    return lfbd_rpc_owned(directory,operation,0);
}
#endif
