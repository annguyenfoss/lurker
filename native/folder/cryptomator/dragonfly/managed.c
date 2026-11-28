/* LGPL-3.0-or-later. Public FUSE3 custom I/O and broker close-proof adapter.
 * Mount and normal unmount remain exclusively in the native root broker.
 * This library executes only as the permanently dropped caller.
 */
#ifndef __DragonFly__
#error native DragonFly required
#endif
#define FUSE_USE_VERSION 317
#include <fuse.h>
#include <fuse_lowlevel.h>
#include <vfs/fuse/fuse_abi.h>
#include <sys/stat.h>
#include <sys/uio.h>
#include <errno.h>
#include <fcntl.h>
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

static int readable_fifo(int fd) {
    struct stat info;
    int flags=fcntl(fd,F_GETFL);
    // DragonFly pipe endpoints are bidirectional and report O_RDWR. The
    // inherited endpoint is readable; its exclusive peer stays in the broker.
    return flags>=0 && (flags&O_ACCMODE)!=O_WRONLY && !fstat(fd,&info) && S_ISFIFO(info.st_mode);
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
        (error==ENODEV || error==ENOTCONN);
}

static struct channel_state state;
static struct fuse *owned_fuse;
static pthread_t authority_thread;
static int attempted,thread_started,thread_joined,loop_completed,disposed;

static ssize_t refuse_read(int error) {
    atomic_store(&state.terminal_error,error);
    atomic_store(&state.loop_ended,1);
    errno=error;
    return -1;
}

static ssize_t receive_request(int fd,void *buffer,size_t size,void *userdata) {
    (void)userdata;
    if(fd!=3) return refuse_read(EBADF);
    ssize_t got;
    do {got=read(fd,buffer,size);}while(got<0 && (errno==EINTR || errno==ENOENT));
    if(got<=0) {
        int error=got<0 ? errno : 0;
        atomic_store(&state.terminal_error,error);atomic_store(&state.loop_ended,1);
        dprintf(2,"{\"event\":\"native_fuse3_end\",\"errno\":%d,\"prepared\":%d}\n",error,atomic_load(&state.prepared));
        // libfuse3 recognizes ENODEV as natural endpoint end. Preserve the
        // actual native error separately for the independent disposal gate.
        errno=(error==ENODEV || error==ENOTCONN) ? ENODEV : error ? error : EIO;
        return -1;
    }
    if(got<(ssize_t)sizeof(struct fuse_in_header)) return refuse_read(EIO);
    struct fuse_in_header header;memcpy(&header,buffer,sizeof(header));
    if(header.len!=(uint32_t)got) return refuse_read(EIO);
    if(header.opcode==FUSE_INIT) {
        if(got!=(ssize_t)(sizeof(header)+sizeof(struct fuse_init_in)) ||
           atomic_exchange(&state.init_seen,1)) return refuse_read(EPROTO);
        atomic_store(&state.init_unique,header.unique);
    }
    return got;
}

static ssize_t refuse_write(int error) {
    atomic_store(&state.uncertain,1);errno=error;return -1;
}

static ssize_t send_reply(int fd,struct iovec *iov,int count,void *userdata) {
    (void)userdata;
    if(fd!=3 || count<=0 || count>IOV_MAX || iov[0].iov_len<sizeof(struct fuse_out_header)) return refuse_write(EIO);
    size_t length=0;
    for(int i=0;i<count;i++) {if(iov[i].iov_len>SSIZE_MAX-length) return refuse_write(EIO);length+=iov[i].iov_len;}
    struct fuse_out_header header;memcpy(&header,iov[0].iov_base,sizeof(header));
    if(header.len!=length) return refuse_write(EIO);
    int is_init=atomic_load(&state.init_seen) && header.unique==atomic_load(&state.init_unique) &&
                !header.error && !atomic_load(&state.init_acknowledged);
    _Static_assert(sizeof(struct fuse_out_header)==16 && sizeof(struct fuse_init_out)==64,
                   "native INIT dimensions differ from frozen ABI");
    if(is_init && length!=sizeof(header)+sizeof(struct fuse_init_out)) return refuse_write(EIO);
    ssize_t sent;
    do {sent=writev(fd,iov,count);}while(sent<0 && errno==EINTR);
    if(sent<0 || (size_t)sent!=length) return refuse_write(sent<0 ? errno : EIO);
    if(is_init && !atomic_exchange(&state.init_acknowledged,1) && acknowledgement("LDFG1\n")) return refuse_write(EIO);
    return sent;
}

void *dfly_fuse_create(struct fuse_args *args,const struct fuse_operations *ops,size_t size,void *userdata) {
    if(attempted++ || !getuid() || getuid()!=geteuid() || getgid()!=getegid() || !readable_fifo(7) || !readable_fifo(5)) return NULL;
    const char *marker=getenv("LURKER_DFLY_MANAGED");
    struct stat endpoint,device,source;
    if(!marker || strcmp(marker,"1") || stat("/dev/fuse",&device) || fstat(3,&endpoint) ||
       !S_ISCHR(endpoint.st_mode) || endpoint.st_rdev!=device.st_rdev ||
       fstat(4,&source) || !S_ISDIR(source.st_mode) || source.st_uid!=getuid() || (source.st_mode&0022)) return NULL;
    struct sigaction action;memset(&action,0,sizeof(action));action.sa_handler=SIG_IGN;
    if(sigemptyset(&action.sa_mask) || sigaction(SIGTERM,&action,NULL) || sigaction(SIGINT,&action,NULL) ||
       sigaction(SIGPIPE,&action,NULL)) return NULL;
    owned_fuse=fuse_new(args,ops,size,userdata);
    if(!owned_fuse) return NULL;
    struct fuse_custom_io io={.read=receive_request,.writev=send_reply};
    if(fuse_session_custom_io(fuse_get_session(owned_fuse),&io,sizeof(io),3)) return NULL;
    return owned_fuse;
}

int dfly_fuse_loop(void *handle) {
    if(!owned_fuse || handle!=owned_fuse || thread_started++) return -EINVAL;
    if(pthread_create(&authority_thread,NULL,authority_reader,&state)) return -EIO;
    if(acknowledgement("LDFA1\n")) return -EIO;
    int result=fuse_loop(owned_fuse);
    if(result || !atomic_load(&state.loop_ended) || !atomic_load(&state.prepared)) return result ? result : -EIO;
    // No abort, fuse_exit or unmount call. Missing commit keeps this thread and
    // every Java callback/crypto owner alive. EOF/invalid proof becomes sticky.
    if(pthread_join(authority_thread,NULL)) return -EIO;
    thread_joined=1;
    if(!can_dispose(&state,result)) return -EIO;
    loop_completed=1;
    dprintf(2,"{\"event\":\"native_fuse3_close_authority_committed\"}\n");
    return 0;
}

int dfly_fuse_destroy(void *handle) {
    if(!owned_fuse || handle!=owned_fuse || disposed || !thread_joined || !loop_completed || !can_dispose(&state,0)) return -EBUSY;
    disposed=1;
    fuse_destroy(owned_fuse);owned_fuse=NULL;
    return 0;
}
