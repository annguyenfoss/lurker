/* Native CryFS bootstrap and public libfuse2 channel adapter candidate.
 * Root touches only empty arena pages and validates descriptor metadata.
 * Password/config/key/payload handling starts after irreversible caller drop.
 * Native mount/unmount belong exclusively to the separate root broker.
 */
#ifndef __DragonFly__
#error native DragonFly required
#endif
#define FUSE_USE_VERSION 29
#include <fuse.h>
#include <fuse_lowlevel.h>
#include <vfs/fuse/fuse_abi.h>
#include <sys/stat.h>
#include <sys/uio.h>
#include <errno.h>
#include <fcntl.h>
#include <grp.h>
#include <limits.h>
#include <pthread.h>
#include <signal.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include "locked-arena.h"
#include "managed.h"

static int admitted;
static char original_source[4096];
static _Atomic int channel_active;

static unsigned caller_number(const char *name) {
    const char *value=getenv(name);char *end;
    if(!value || !*value || strspn(value,"0123456789")!=strlen(value)) _exit(81);
    errno=0;unsigned long n=strtoul(value,&end,10);
    if(errno || *end || !n || n>INT_MAX) _exit(81);
    return (unsigned)n;
}

static int same_directory(int fd,const char *path,uid_t uid) {
    struct stat held,alias;
    return !fstat(fd,&held) && !stat(path,&alias) && S_ISDIR(held.st_mode) &&
        held.st_uid==uid && !(held.st_mode&0022) && held.st_dev==alias.st_dev && held.st_ino==alias.st_ino;
}

static int readable_fifo(int fd) {
    struct stat info;
    int flags=fcntl(fd,F_GETFL);
    // DragonFly pipe endpoints are bidirectional and report O_RDWR. The
    // inherited endpoint is readable; its exclusive peer stays in the broker.
    return flags>=0 && (flags&O_ACCMODE)!=O_WRONLY && !fstat(fd,&info) && S_ISFIFO(info.st_mode);
}

int df_cryfs_bootstrap(int argc,const char *argv[]) {
    if(admitted || getuid() || geteuid() || (argc!=4 && argc!=8) || strcmp(argv[1],"-f")) return -1;
    if(argc==8 && (strcmp(argv[2],"--cipher") || strcmp(argv[3],"aes-256-gcm") ||
                  strcmp(argv[4],"--blocksize") || strcmp(argv[5],"16384"))) return -1;
    const char *source_path=argv[argc-2],*mount_path=argv[argc-1];
    const char *marker=getenv("LURKER_CRYFS_MANAGED"),*state_path=getenv("CRYFS_LOCAL_STATE_DIR");
    const char *original=getenv("LURKER_CRYFS_ORIGINAL_SOURCE");
    if(!marker || strcmp(marker,"1") || !state_path || !original || original[0]!='/' || strlen(original)>=sizeof(original_source)) return -1;
    strcpy(original_source,original);
    uid_t uid=caller_number("SUDO_UID");gid_t gid=caller_number("SUDO_GID");
    char prefix[80],target[90],localstate[90];
    if(strlen(source_path)>=sizeof(prefix)) return -1;
    strcpy(prefix,source_path);
    char *slash=strrchr(prefix,'/');if(!slash || strcmp(slash,"/b")) return -1;*slash=0;
    if(strncmp(prefix,"/var/run/ldf-",13) || !prefix[13] ||
       strspn(prefix+13,"abcdefghijklmnopqrstuvwxyz0123456789-")!=strlen(prefix+13)) return -1;
    if(snprintf(target,sizeof(target),"%s/m",prefix)>=(int)sizeof(target) ||
       snprintf(localstate,sizeof(localstate),"%s/s",prefix)>=(int)sizeof(localstate) ||
       strcmp(target,mount_path) || strcmp(localstate,state_path)) return -1;
    struct stat state,mount_target,fuse,device,ack,input;
    if(lstat(prefix,&state) || !S_ISDIR(state.st_mode) || state.st_uid || state.st_mode&0022 ||
       lstat(target,&mount_target) || !S_ISDIR(mount_target.st_mode) || mount_target.st_uid || (mount_target.st_mode&07777) ||
       stat("/dev/fuse",&device) || fstat(3,&fuse) || !S_ISCHR(fuse.st_mode) || fuse.st_rdev!=device.st_rdev ||
       fstat(5,&ack) || !S_ISFIFO(ack.st_mode) || fstat(0,&input) || !S_ISFIFO(input.st_mode) ||
       !readable_fifo(7) ||
       !same_directory(4,source_path,uid) || !same_directory(6,state_path,uid)) return -1;
    if(df_key_arena_init()) return -1;
    struct sigaction action;memset(&action,0,sizeof(action));action.sa_handler=SIG_IGN;
    if(sigemptyset(&action.sa_mask) || sigaction(SIGTERM,&action,NULL) || sigaction(SIGINT,&action,NULL) ||
       sigaction(SIGPIPE,&action,NULL)) _exit(82);
    umask(077);
    if(setgroups(1,&gid) || setresgid(gid,gid,gid) || setresuid(uid,uid,uid) ||
       df_key_arena_caller(uid,gid) || chdir("/")) _exit(82);
    errno=0;if(setuid(0)!=-1 || errno!=EPERM) _exit(82);
    admitted=1;
    return 0;
}

int df_cryfs_finish(int status) {
    if(!admitted || atomic_load(&channel_active) || df_key_arena_close()) _exit(83);
    return status;
}

const char *df_cryfs_original_source(void) {
    if(!admitted) _exit(83);
    return original_source;
}

static int acknowledgement(const char *message) {
    ssize_t result;
    do {result=write(5,message,6);}while(result<0 && errno==EINTR);
    return result==6 ? 0 : -1;
}

struct channel_state {
    _Atomic uint64_t init_unique;
    _Atomic int init_seen;
    _Atomic int init_acknowledged;
    _Atomic int prepared,committed,uncertain,loop_ended,terminal_error;
};

static void *authority_reader(void *argument) {
    struct channel_state *state=argument;
    for(;;) {
        char command[6];size_t received=0;
        while(received<sizeof(command)) {
            ssize_t got=read(7,command+received,sizeof(command)-received);
            if(got<0 && errno==EINTR) continue;
            if(got<=0) goto uncertain;
            received+=got;
        }
        if(!memcmp(command,"LDFB1\n",6)) {
            if(atomic_load(&state->uncertain) || atomic_load(&state->loop_ended) ||
               atomic_exchange(&state->prepared,1) || acknowledgement("LDFB1\n")) goto uncertain;
        } else if(!memcmp(command,"LDFR1\n",6)) {
            if(atomic_load(&state->uncertain) || atomic_load(&state->loop_ended) ||
               !atomic_load(&state->prepared) || atomic_load(&state->committed)) goto uncertain;
            atomic_store(&state->prepared,0);
            if(acknowledgement("LDFR1\n")) goto uncertain;
        } else if(!memcmp(command,"LDFU1\n",6)) {
            if(atomic_load(&state->uncertain) || !atomic_load(&state->prepared) || atomic_load(&state->committed)) goto uncertain;
            atomic_store(&state->committed,1);
            return NULL;
        } else goto uncertain;
    }
uncertain:
    atomic_store(&state->uncertain,1);
    return NULL;
}

static int can_dispose(const struct channel_state *state,int loop_result) {
    int error=atomic_load(&state->terminal_error);
    return !loop_result && atomic_load(&state->loop_ended) && atomic_load(&state->prepared) &&
        atomic_load(&state->committed) && !atomic_load(&state->uncertain) &&
        (!error || error==ENODEV || error==ENOTCONN);
}

static int receive_request(struct fuse_chan **channel,char *buffer,size_t size) {
    ssize_t got;
    do {got=read(fuse_chan_fd(*channel),buffer,size);}while(got<0 && (errno==EINTR || errno==ENOENT));
    if(got<=0) {
        int error=got<0 ? errno : 0;
        struct channel_state *state=fuse_chan_data(*channel);
        atomic_store(&state->terminal_error,error);atomic_store(&state->loop_ended,1);
        dprintf(2,"{\"event\":\"native_fuse_end\",\"errno\":%d,\"prepared\":%d}\n",error,atomic_load(&state->prepared));
        if(!error || error==ENODEV || error==ENOTCONN) {fuse_session_exit(fuse_chan_session(*channel));return 0;}
        return -error;
    }
    if(got<(ssize_t)sizeof(struct fuse_in_header)) return -EIO;
    struct fuse_in_header header;memcpy(&header,buffer,sizeof(header));
    if(header.len!=(uint32_t)got) return -EIO;
    if(header.opcode==FUSE_INIT) {
        struct channel_state *state=fuse_chan_data(*channel);
        // Stock DragonFly allocates its first request with unique0. Track
        // observation separately rather than using that valid ID as a sentinel.
        if(atomic_exchange(&state->init_seen,1)) return -EPROTO;
        atomic_store(&state->init_unique,header.unique);
    }
    return (int)got;
}

static int send_reply(struct fuse_chan *channel,const struct iovec iov[],size_t count) {
    if(!iov) return 0;
    if(!count || count>IOV_MAX || iov[0].iov_len<sizeof(struct fuse_out_header)) return -EIO;
    size_t length=0;
    for(size_t i=0;i<count;i++) {if(iov[i].iov_len>SSIZE_MAX-length) return -EIO;length+=iov[i].iov_len;}
    struct fuse_out_header header;memcpy(&header,iov[0].iov_base,sizeof(header));
    if(header.len!=length) return -EIO;
    struct channel_state *state=fuse_chan_data(channel);
    uint64_t init_unique=atomic_load(&state->init_unique);
    int is_init=atomic_load(&state->init_seen) && header.unique==init_unique && !header.error &&
                !atomic_load(&state->init_acknowledged);
    const struct iovec *vectors=iov;
    struct iovec native_vectors[2];
    struct fuse_init_out native_init={0};
    _Static_assert(sizeof(struct fuse_out_header)==16 && sizeof(struct fuse_init_out)==64 &&
                   offsetof(struct fuse_init_out,max_write)==20 && offsetof(struct fuse_init_out,time_gran)==24,
                   "native INIT layout differs from frozen ABI");
    if(is_init && length==sizeof(header)+24) {
        // The installed FUSE2 2.9.9 protocol19 emits its original 24-byte
        // prefix. Stock DragonFly protocol28 audits a full 64-byte body even
        // for that negotiated minor. Preserve its fields; zero all additions.
        if(count!=2 || iov[0].iov_len!=sizeof(header) || iov[1].iov_len!=24) return -EIO;
        memcpy(&native_init,iov[1].iov_base,24);
        length=sizeof(header)+sizeof(native_init);header.len=length;
        native_vectors[0]=(struct iovec){&header,sizeof(header)};
        native_vectors[1]=(struct iovec){&native_init,sizeof(native_init)};
        vectors=native_vectors;count=2;
    }
    if(is_init && length!=sizeof(header)+sizeof(native_init)) return -EIO;
    ssize_t written;
    do {written=writev(fuse_chan_fd(channel),vectors,(int)count);}while(written<0 && errno==EINTR);
    if(written<0) return -errno;
    if((size_t)written!=length) return -EIO;
    if(is_init && !atomic_exchange(&state->init_acknowledged,1)) {
        // Native INIT reply was actually delivered, rather than just prepared.
        if(acknowledgement("LDFG1\n")) return -EIO;
    }
    return 0;
}

static void destroy_channel(struct fuse_chan *channel) {
    // Public fuse_destroy owns channel destruction. Never invoke unmount here.
    int fd=fuse_chan_fd(channel);if(fd>=0) close(fd);
}

int df_cryfs_fuse_main(int argc,char **argv,const struct fuse_operations *ops,size_t ops_size,void *data) {
    if(!admitted || atomic_exchange(&channel_active,1)) _exit(84);
    (void)argc;(void)argv;
    // Bootstrap accepts only the broker's fixed foreground/profile arguments.
    // Mount-only fsname/subtype options generated by CryFS belong to the broker,
    // rather than fuse_new (there is deliberately no fuse_mount call here).
    char *options[]={"cryfs","-o","big_writes",NULL};
    struct fuse_args args=FUSE_ARGS_INIT(3,options);
    struct channel_state state={0};
    struct fuse_chan_ops channel_ops={.receive=receive_request,.send=send_reply,.destroy=destroy_channel};
    struct fuse_chan *channel=fuse_chan_new(&channel_ops,3,0x21000,&state);
    if(!channel) _exit(84);
    struct fuse *fs=fuse_new(channel,&args,ops,ops_size,data);
    if(!fs) {fuse_chan_destroy(channel);_exit(84);}
    pthread_t authority_thread;
    if(pthread_create(&authority_thread,NULL,authority_reader,&state)) _exit(84);
    // Config authentication and upstream filesystem sanity checks precede this
    // function. Root may now mount the already opened native FUSE endpoint.
    if(acknowledgement("LDFA1\n")) _exit(85);
    int result=fuse_loop_mt(fs);
    // A dead channel alone is never close authority. Keep adapter/key owners
    // alive until the root broker proves its own normal unmount returned0.
    if(pthread_join(authority_thread,NULL) || !can_dispose(&state,result)) {
        dprintf(2,"{\"event\":\"close_authority_unconfirmed_retained\"}\n");
        for(;;) pause();
    }
    dprintf(2,"{\"event\":\"native_close_authority_committed\"}\n");
    fuse_destroy(fs);fuse_opt_free_args(&args);
    atomic_store(&channel_active,0);
    return 0;
}

void df_cryfs_request_close(void) {
    if(!admitted || !atomic_load(&channel_active) || acknowledgement("LDFC1\n")) _exit(87);
    // Root attempts normal close. Busy refusal leaves this engine serving.
}
