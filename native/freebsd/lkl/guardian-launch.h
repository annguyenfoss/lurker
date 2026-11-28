/* SPDX-License-Identifier: MIT
 * Standalone native guardian composition for regular-file pilot sources.
 * No LKL operation occurs here. The real worker inherits only channel3/source4.
 * Root/provider admission is deliberately a separate, unenabled policy gate.
 */
#ifndef LURKER_FREEBSD_LKL_GUARDIAN_LAUNCH_H
#define LURKER_FREEBSD_LKL_GUARDIAN_LAUNCH_H
#include "guardian-worker.h"

static void lfbd_signal(int number){(void)number;}
static inline int lfbd_hold(const char *stage) {
    fprintf(stderr,"guardian launch retained at %s errno=%d; no automatic source release\n",stage,errno);
    for(;;)sleep(1);
}
static inline int lfbd_main(const char *directory,const char *source_path,
                           const char *target,const char *type) {
    if(!getuid() || getuid()!=geteuid() || getgid()!=getegid() || !lfbw_filesystem(type)) {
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
    int dir=open(directory,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    struct stat private_stat;
    if(dir<0 || fstat(dir,&private_stat)<0 || private_stat.st_uid!=getuid() ||
        (private_stat.st_mode&07777)!=0700)return 1;
    int source=open(source_path,O_RDWR|O_NOFOLLOW|O_CLOEXEC);
    int status=openat(dir,"status",O_RDWR|O_CREAT|O_EXCL|O_NOFOLLOW|O_CLOEXEC,0600);
    int log=openat(dir,"worker.log",O_WRONLY|O_CREAT|O_EXCL|O_NOFOLLOW|O_CLOEXEC,0600);
    if(source<3 || status<3 || log<3 || lfbg_private_regular(source,NULL)<0 ||
        lfbg_private_regular(status,NULL)<0 || lfbg_private_regular(log,NULL)<0 ||
        fsync(dir)<0 || close(dir)<0)return 1;
    struct lfbn_watch watch;
    if(lfbn_init(&watch,target,source_path)<0 || lfbn_before(&watch)!=0)return 1;
    int pair[2];
    if(socketpair(AF_LOCAL,SOCK_STREAM|SOCK_CLOEXEC,0,pair)<0 ||
        lfbg_enable_credentials(pair[0])<0 || lfbg_enable_credentials(pair[1])<0)return 1;
    char *argv[]={executable.path,"--worker-v2",canonical,(char *)target,(char *)type,NULL};
    char *environment[]={"PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin","LANG=C","LC_ALL=C",NULL};
    struct lfbg_spawn_inputs input={executable.path,argv,environment,pair[1],source,status,log};
    pid_t child;int spawned=lfbg_spawn_worker(&input,&child);
    if(spawned==LFBG_SPAWN_FAILED)return 1;
    if(spawned!=LFBG_SPAWN_STARTED || close(pair[1])<0 || close(log)<0)return lfbd_hold("spawn");
    struct lfbg_process owner,worker;struct lfbg_source held;struct lfbg_status_identity lease;
    if(lfbg_process_capture(getpid(),&owner)<0 || lfbg_process_capture(child,&worker)<0 ||
        lfbg_source_capture(source,&held)<0 || lfbg_status_capture(status,&lease)<0)return lfbd_hold("identity");
    struct lfg_message bind={0};
    bind.kind=LFG_BIND;bind.state=LFG_STARTING;bind.source_kind=held.kind;
    bind.filesystem=lfbw_filesystem(type);bind.required_checks=LFG_C_ALL;bind.sequence=1;bind.uid=getuid();
    bind.guardian_pid=owner.pid;bind.guardian_birth_sec=owner.birth_sec;bind.guardian_birth_usec=owner.birth_usec;
    bind.worker_pid=worker.pid;bind.worker_birth_sec=worker.birth_sec;bind.worker_birth_usec=worker.birth_usec;
    lfbg_process_boot_bytes(&owner,bind.boot_id);
    arc4random_buf(bind.session_nonce,sizeof(bind.session_nonce));
    arc4random_buf(bind.request_nonce,sizeof(bind.request_nonce));
    memcpy(bind.component_sha256,executable.sha256,32);
    bind.source_dev=held.device;bind.source_ino=held.inode;bind.source_size=held.bytes;
    bind.status_dev=lease.device;bind.status_ino=lease.inode;
    bind.native_id[2]=watch.underlay.st_dev;bind.native_id[3]=watch.underlay.st_ino;
    struct lfbs_native native={&watch,watch.underlay.st_dev,watch.underlay.st_ino,lfbn_ready,lfbn_absent};
    struct lfbs_service service;
    int begin=lfbs_begin(&service,&bind,child,&source,&status,&pair[0],directory,&native);
    if(begin==LFBS_NOT_TRANSFERRED)return lfbd_hold("service-transfer");
    service.terminal_executable_fd=executable.fd;executable.fd=-1;service.terminal_retire=1;
    fprintf(stderr,"guardian native bootstrap pid=%ld worker=%ld retained=%d\n",(long)getpid(),(long)child,begin==LFBS_RETAINED);
    while(!service.terminal_done)(void)lfbs_step(&service,50);
    int error=service.terminal_error;
    if(lfbn_close(&watch)<0 && !error)error=errno?errno:EIO;
    return error?1:0;
}

/* The regular pilot reads a private status record only as discovery context.
 * Every result still requires live native peer/binding/nonce validation. RETIRE
 * additionally requires the terminal handshake and native exit0. Production
 * core will persist independent source/status/boot/component identities before
 * launch; this pilot entry does not supply root/provider product admission.
 */
static inline int lfbd_rpc(const char *directory,const char *operation) {
    uint32_t kind=!strcmp(operation,"query")?LFG_QUERY:!strcmp(operation,"close")?LFG_CLOSE:
        !strcmp(operation,"retire")?LFG_RETIRE:0;
    if(!kind || !getuid() || getuid()!=geteuid() || getgid()!=getegid())return 1;
    char canonical[PATH_MAX];struct stat ds,st,named;
    if(!realpath(directory,canonical) || strcmp(directory,canonical))return 1;
    int dir=open(directory,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    if(dir<0 || fstat(dir,&ds)<0 || ds.st_uid!=getuid() || (ds.st_mode&07777)!=0700)return 1;
    int status=openat(dir,"status",O_RDONLY|O_NOFOLLOW|O_CLOEXEC);
    if(status<0 || fstat(status,&st)<0 || !S_ISREG(st.st_mode) || st.st_uid!=getuid() ||
        st.st_nlink!=1 || (st.st_mode&07777)!=0600 || st.st_size!=LFG_FRAME_SIZE)return 1;
    uint8_t bytes[LFG_FRAME_SIZE];struct lfg_message identity,request,reply;
    if(pread(status,bytes,sizeof(bytes),0)!=sizeof(bytes) ||
        lfg_decode(&identity,bytes,sizeof(bytes))!=LFG_OK || identity.uid!=getuid() ||
        identity.status_dev!=(uint64_t)st.st_dev || identity.status_ino!=(uint64_t)st.st_ino ||
        fstatat(dir,"status",&named,AT_SYMLINK_NOFOLLOW)<0 ||
        named.st_dev!=st.st_dev || named.st_ino!=st.st_ino)return 1;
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
        "\"native_fsid\":[%llu,%llu],\"uid\":%llu,\"sequence\":%llu}\n",operation,reply.state,reply.flags,
        (unsigned long long)reply.completed_checks,reply.error,reply.wait_kind,reply.wait_value,
        (unsigned long long)reply.guardian_pid,(unsigned long long)reply.worker_pid,
        (unsigned long long)reply.native_id[0],(unsigned long long)reply.native_id[1],
        (unsigned long long)reply.uid,(unsigned long long)reply.sequence);
    return 0;
}
#endif
