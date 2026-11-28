/* SPDX-License-Identifier: MIT
 * Phase-A user-only service composition. Every source is an owned 4KiB file;
 * native mount outcomes are explicitly fake. No LKL, FUSE, device, ioctl,
 * mount/unmount, privilege change, signal or production finalization is used.
 */
#include "../../../lkl/guardian-protocol.h"
#include <sys/types.h>
#include <unistd.h>
#include <errno.h>
static int late_status_error, clean_status_visible, initial_status_error;
static int status_sync(int fd) {
    int rc=fsync(fd);
    if (!rc && late_status_error) {
        uint8_t bytes[LFG_FRAME_SIZE];struct lfg_message m;
        if (pread(fd,bytes,sizeof(bytes),0)==sizeof(bytes) &&
            lfg_decode(&m,bytes,sizeof(bytes))==LFG_OK && lfg_clean_candidate(&m)) {
            clean_status_visible=1;errno=EIO;return -1;
        }
    }
    return rc;
}
static ssize_t status_write(int fd,const void *bytes,size_t size,off_t offset) {
    if (clean_status_visible || initial_status_error) {errno=EIO;return -1;}
    return pwrite(fd,bytes,size,offset);
}
#define LFBG_STATUS_FSYNC status_sync
#define LFBG_STATUS_PWRITE status_write
#include "../guardian-service.h"
#include <sha256.h>
#include <stdio.h>
extern char **environ;
static unsigned checks,cases;
#define CHECK(x) do {++checks;if(!(x)){fprintf(stderr,"check%u line%u %s errno=%d\n",checks,__LINE__,#x,errno);exit(90);}}while(0)
struct fake_native {int control;const char *mode;unsigned ready,absence;};
static void path(char out[PATH_MAX],const char *directory,const char *name) {
    int n=snprintf(out,PATH_MAX,"%s/%s",directory,name);CHECK(n>0 && n<PATH_MAX);
}
static int64_t milliseconds(void) {int64_t now;CHECK(!lfbg_now_ms(&now));return now;}
static unsigned char marker(int fd) {unsigned char byte;CHECK(pread(fd,&byte,1,0)==1);return byte;}
static void set_marker(int fd,unsigned char byte) {CHECK(pwrite(fd,&byte,1,0)==1 && !fsync(fd));}
static void await_marker(int fd,unsigned char byte) {
    int64_t end=milliseconds()+5000;
    while(marker(fd)<byte && milliseconds()<end)usleep(1000);
    CHECK(marker(fd)>=byte);
}
static int fake_ready(void *opaque,const struct lfg_message *expected,const struct lfg_message *ready) {
    struct fake_native *c=opaque;++c->ready;
    if (ready->native_id[0]!=42 || ready->native_id[1]!=43 ||
        ready->native_id[2]!=expected->native_id[2] || ready->native_id[3]!=expected->native_id[3]) {
        errno=ESTALE;return -1;
    }
    return 0;
}
static int fake_absent(void *opaque,const struct lfg_message *identity) {
    struct fake_native *c=opaque;(void)identity;++c->absence;
    if (!strcmp(c->mode,"busy") && marker(c->control)<2)return LFGR_BUSY;
    if (!strcmp(c->mode,"second-absence-busy") && c->absence>=2)return LFGR_BUSY;
    return 0;
}
static void digest(const char *self,uint8_t output[32]) {
    int fd=open(self,O_RDONLY|O_NOFOLLOW|O_CLOEXEC);CHECK(fd>=0);
    struct stat st;CHECK(!fstat(fd,&st) && S_ISREG(st.st_mode) && st.st_uid==getuid() && !(st.st_mode&0022));
    char hex[65];CHECK(SHA256_Fd(fd,hex)!=NULL && !close(fd));
    for(size_t i=0;i<32;++i){unsigned byte;CHECK(sscanf(hex+2*i,"%2x",&byte)==1);output[i]=(uint8_t)byte;}
}
static struct lfg_message binding(int source,int status,pid_t child,const char *self) {
    struct lfg_message m={0};struct stat s,t;
    struct lfbg_process owner,worker;
    CHECK(!fstat(source,&s) && !fstat(status,&t));
    CHECK(!lfbg_process_capture(getpid(),&owner) && !lfbg_process_capture(child,&worker));
    m.kind=LFG_BIND;m.state=LFG_STARTING;m.source_kind=LFG_SOURCE_REGULAR;
    m.filesystem=2;m.required_checks=LFG_C_ALL;m.sequence=1;m.uid=getuid();
    m.guardian_pid=owner.pid;m.guardian_birth_sec=owner.birth_sec;m.guardian_birth_usec=owner.birth_usec;
    m.worker_pid=worker.pid;m.worker_birth_sec=worker.birth_sec;m.worker_birth_usec=worker.birth_usec;
    lfbg_process_boot_bytes(&owner,m.boot_id);arc4random_buf(m.session_nonce,sizeof(m.session_nonce));
    arc4random_buf(m.request_nonce,sizeof(m.request_nonce));digest(self,m.component_sha256);
    m.source_dev=s.st_dev;m.source_ino=s.st_ino;m.source_size=(uint64_t)s.st_size;
    m.status_dev=t.st_dev;m.status_ino=t.st_ino;
    m.native_id[2]=s.st_dev;m.native_id[3]=s.st_ino;
    CHECK(lfg_validate(&m)==LFG_OK);return m;
}
static void send_progress(struct lfbg_stream *stream,struct lfg_message *m,uint32_t kind,uint32_t state) {
    int64_t end;CHECK(!lfbg_deadline(1000,&end));m->kind=kind;m->state=state;++m->sequence;
    CHECK(!lfbg_send_until(stream,m,end));
}
static int dummy_worker(const char *self,const char *mode) {
    CHECK(!lfbg_worker_fds_prepare());
    CHECK((fcntl(3,F_GETFD)&FD_CLOEXEC) && (fcntl(4,F_GETFD)&FD_CLOEXEC));
    CHECK(fcntl(5,F_GETFD)<0 && errno==EBADF);
    CHECK(fcntl(100,F_GETFD)<0 && errno==EBADF);
    char ignored;CHECK(read(0,&ignored,1)==0 && getpgrp()==getpid());
    struct lfbg_process owner;CHECK(!lfbg_process_capture(getppid(),&owner));
    struct lfbg_stream stream;CHECK(!lfbg_stream_init(&stream,3,&owner,LFBG_PUBLIC_LIVE));
    struct lfg_message m;int64_t end;CHECK(!lfbg_deadline(1000,&end));
    int received=lfbg_receive_until(&stream,&m,end);
    if (!strcmp(mode,"launch-status-error")) {
        CHECK(received<0 && errno==ETIMEDOUT && marker(4)==0);
        fprintf(stderr,"FAKE_UNBOUND pid=%d status_error_withheld_BIND\n",getpid());
        CHECK(!close(4) && !close(3));return 0;
    }
    CHECK(received==1 && m.kind==LFG_BIND);
    struct lfbg_process own;CHECK(!lfbg_process_capture(getpid(),&own));
    uint8_t hash[32];digest(self,hash);
    CHECK(m.worker_pid==own.pid && m.worker_birth_sec==own.birth_sec && m.worker_birth_usec==own.birth_usec);
    CHECK(m.guardian_pid==owner.pid && m.guardian_birth_sec==owner.birth_sec && m.guardian_birth_usec==owner.birth_usec);
    CHECK(!memcmp(hash,m.component_sha256,sizeof(hash)));
    struct lfbg_source source;CHECK(!lfbg_source_capture(4,&source));
    CHECK(m.source_dev==source.device && m.source_ino==source.inode && m.source_size==source.bytes);
    fprintf(stderr,"FAKE_BOUND pid=%d birth=%llu.%llu channel3 source4 status5=absent\n",getpid(),
        (unsigned long long)own.birth_sec,(unsigned long long)own.birth_usec);
    if (!strcmp(mode,"startup"))await_marker(4,1);
    m.native_id[0]=!strcmp(mode,"wrong-ready")?99:42;m.native_id[1]=43;
    if (!strcmp(mode,"partial")) {
        uint8_t frame[LFG_FRAME_SIZE];m.kind=LFG_READY;m.state=LFG_RUNNING;++m.sequence;
        CHECK(lfg_encode(frame,sizeof(frame),&m)==LFG_OK && send(3,frame,17,MSG_NOSIGNAL)==17);
        await_marker(4,1);CHECK(!close(4) && !close(3));return 0;
    }
    send_progress(&stream,&m,LFG_READY,LFG_RUNNING);
    if (strcmp(mode,"queued"))await_marker(4,1);
    m.completed_checks=LFG_C_ALL;send_progress(&stream,&m,LFG_DRAINED,LFG_WORKER_DRAINED);
    CHECK(!fsync(4) && !close(4) && !close(3));
    return !strcmp(mode,"exit1")?1:0;
}
static void write_context(const char *directory,const struct lfg_message *m) {
    char name[PATH_MAX];path(name,directory,"client-context");
    int fd=open(name,O_WRONLY|O_CREAT|O_TRUNC|O_NOFOLLOW|O_CLOEXEC,0600);CHECK(fd>=0);
    uint8_t bytes[LFG_FRAME_SIZE];CHECK(lfg_encode(bytes,sizeof(bytes),m)==LFG_OK);
    CHECK(write(fd,bytes,sizeof(bytes))==sizeof(bytes) && !fsync(fd) && !close(fd));
}
static struct lfg_message read_context(const char *directory) {
    char name[PATH_MAX];path(name,directory,"client-context");
    int fd=open(name,O_RDONLY|O_NOFOLLOW|O_CLOEXEC);CHECK(fd>=0);
    uint8_t bytes[LFG_FRAME_SIZE];struct lfg_message m;
    CHECK(read(fd,bytes,sizeof(bytes))==sizeof(bytes) && !close(fd));
    CHECK(lfg_decode(&m,bytes,sizeof(bytes))==LFG_OK);return m;
}
/* A separate exec client has no inherited custody descriptors. The context is
 * a test-owner bootstrap, never proof read from a production status file. */
static int dummy_client(const char *directory,const char *action,const char *want) {
    struct lfg_message identity=read_context(directory),request,reply;
    struct lfbg_process owner;CHECK(!lfbg_process_capture((pid_t)identity.guardian_pid,&owner));
    CHECK(owner.birth_sec==identity.guardian_birth_sec && owner.birth_usec==identity.guardian_birth_usec);
    int dir=open(directory,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);CHECK(dir>=0);
    int fd=socket(AF_LOCAL,SOCK_STREAM|SOCK_CLOEXEC,0);CHECK(fd>=0);
    struct sockaddr_un address={.sun_family=AF_LOCAL};
    memcpy(address.sun_path,LFBG_SOCKET_NAME,sizeof(LFBG_SOCKET_NAME));
    address.sun_len=(uint8_t)(offsetof(struct sockaddr_un,sun_path)+sizeof(LFBG_SOCKET_NAME));
    CHECK(!connectat(dir,fd,(struct sockaddr *)&address,address.sun_len));CHECK(!close(dir));
    CHECK(!lfbg_enable_credentials(fd));
    if (!strcmp(action,"partial-public")) {
        CHECK(send(fd,"L",1,MSG_NOSIGNAL)==1);usleep(150000);CHECK(!close(fd));return 0;
    }
    uint32_t kind=!strcmp(action,"retire")?LFG_RETIRE:!strcmp(action,"close")?LFG_CLOSE:LFG_QUERY;
    CHECK(!lfbg_rpc_request(&identity,kind,&request));
    if (!strcmp(action,"wrong-binding"))++request.source_ino;
    struct lfbg_stream stream;CHECK(!lfbg_stream_init(&stream,fd,&owner,LFBG_PUBLIC_LIVE));
    int64_t end;CHECK(!lfbg_deadline(1000,&end) && !lfbg_send_until(&stream,&request,end));
    if (!strcmp(action,"lost-reply")) {
        /* Deliberately discard a queued response, rather than letting a dead
         * requester turn this into an earlier public-authentication refusal. */
        struct pollfd queued={.fd=fd,.events=POLLIN};
        CHECK(poll(&queued,1,1000)==1 && (queued.revents&POLLIN));
        CHECK(!close(fd));return 0;
    }
    int rc=lfbg_receive_until(&stream,&reply,end);
    if (!strcmp(action,"wrong-binding"))CHECK(rc!=1);
    else {
        CHECK(rc==1 && !lfbg_rpc_match(&identity,&request,&reply));
        if (!strcmp(want,"clean"))CHECK(lfg_clean_candidate(&reply));
        else if (!strcmp(want,"retired"))CHECK(reply.state==LFG_RETIRED &&
            reply.flags==LFG_F_ALL && reply.wait_kind==LFG_WAIT_EXITED && !reply.wait_value && !reply.error);
        else if (!strcmp(want,"error"))CHECK(reply.state==LFG_RETAINED && reply.latched_error && !lfg_clean_candidate(&reply));
        else CHECK(!reply.error && !lfg_clean_candidate(&reply));
        fprintf(stderr,"FAKE_RPC kind=%u state=%u nonce=matched nativepeer=live\n",kind,reply.state);
    }
    CHECK(!close(fd));return 0;
}
static pid_t spawn_client(const char *self,const char *directory,const char *action,const char *want,int log) {
    posix_spawn_file_actions_t actions;CHECK(!posix_spawn_file_actions_init(&actions));
    CHECK(!posix_spawn_file_actions_addopen(&actions,0,"/dev/null",O_RDONLY,0));
    CHECK(!posix_spawn_file_actions_adddup2(&actions,log,1));
    CHECK(!posix_spawn_file_actions_adddup2(&actions,log,2));
    CHECK(!posix_spawn_file_actions_addclosefrom_np(&actions,3));
    char *args[]={(char *)self,"--client",(char *)directory,(char *)action,(char *)want,NULL};
    pid_t child;CHECK(!posix_spawn(&child,self,&actions,NULL,args,environ));
    CHECK(!posix_spawn_file_actions_destroy(&actions));return child;
}
static void exchange(struct lfbs_service *s,const char *self,const char *directory,
                      const char *action,const char *want,int log) {
    write_context(directory,&s->guardian.identity);
    pid_t child=spawn_client(self,directory,action,want,log);
    int status=0;pid_t got=0;int64_t end=milliseconds()+2500;
    while(!got && milliseconds()<end){(void)lfbs_step(s,5);got=waitpid(child,&status,WNOHANG);CHECK(got>=0);}
    CHECK(got==child && WIFEXITED(status) && !WEXITSTATUS(status));
}
static void wait_state(struct lfbs_service *s,int ready,int terminal) {
    int64_t end=milliseconds()+2500;
    while(milliseconds()<end) {
        (void)lfbs_step(s,5);
        if ((!ready || s->guardian.ready) && (!terminal || s->guardian.wait_valid))return;
    }
    CHECK(0);
}
static void held_file(const char *directory,const char *which) {
    char name[PATH_MAX];path(name,directory,which);int fd=open(name,O_RDWR|O_NOFOLLOW|O_CLOEXEC);CHECK(fd>=0);
    CHECK(flock(fd,LOCK_EX|LOCK_NB)<0 && (errno==EWOULDBLOCK || errno==EAGAIN));CHECK(!close(fd));
}
#define held_source(directory) held_file(directory,"source")
static void run_case(const char *self,const char *root,const char *mode) {
    char directory[PATH_MAX],name[PATH_MAX];path(directory,root,mode);CHECK(!mkdir(directory,0700));
    path(name,directory,"source");int source=open(name,O_RDWR|O_CREAT|O_EXCL|O_NOFOLLOW|O_CLOEXEC,0600);
    CHECK(source>=0 && !ftruncate(source,4096));
    int control=open(name,O_RDWR|O_NOFOLLOW|O_CLOEXEC);CHECK(control>=0);
    path(name,directory,"status");int status=open(name,O_RDWR|O_CREAT|O_EXCL|O_NOFOLLOW|O_CLOEXEC,0600);CHECK(status>=0);
    path(name,directory,"worker-and-client.log");int log=open(name,O_WRONLY|O_CREAT|O_EXCL|O_NOFOLLOW|O_CLOEXEC,0600);CHECK(log>=0);
    int pair[2];CHECK(!socketpair(AF_LOCAL,SOCK_STREAM|SOCK_CLOEXEC,0,pair));
    CHECK(!lfbg_enable_credentials(pair[0]) && !lfbg_enable_credentials(pair[1]));
    CHECK(dup2(source,100)==100 && !(fcntl(100,F_GETFD)&FD_CLOEXEC));
    uint8_t before_spawn_hash[32];digest(self,before_spawn_hash);
    char *args[]={(char *)self,"--worker",(char *)mode,NULL};
    struct lfbg_spawn_inputs input={self,args,environ,pair[1],source,status,log};pid_t worker;
    CHECK(lfbg_spawn_worker(&input,&worker)==LFBG_SPAWN_STARTED && worker>0);
    CHECK(!close(pair[1]) && !close(100));
    struct lfg_message bind=binding(source,status,worker,self);
    CHECK(!memcmp(before_spawn_hash,bind.component_sha256,sizeof(before_spawn_hash)));
    struct fake_native fake={control,mode,0,0};
    struct lfbs_native native={&fake,bind.source_dev,bind.source_ino,fake_ready,fake_absent};
    struct lfbs_service service;
    initial_status_error=!strcmp(mode,"launch-status-error");
    CHECK(lfbs_begin(&service,&bind,worker,&source,&status,&pair[0],directory,&native)==
        (initial_status_error?LFBS_RETAINED:LFBS_STARTED));
    CHECK(source==-1 && status==-1 && pair[0]==-1);
    service.startup_ms=250;service.frame_ms=80;service.rpc_ms=80;service.completion_ms=250;
    struct lfgr_guardian *g=&service.guardian;
    int negative=initial_status_error || !strcmp(mode,"startup") || !strcmp(mode,"partial") || !strcmp(mode,"closehang") || !strcmp(mode,"exit1") ||
        !strcmp(mode,"wrong-ready") || !strcmp(mode,"status-error") || !strcmp(mode,"second-absence-busy");
    if (initial_status_error) {
        CHECK(g->sticky_error==EIO && !g->ready && !g->drained && service.launch_error);
        held_source(directory);exchange(&service,self,directory,"query","error",log);
        wait_state(&service,0,1);CHECK(!g->ready && !g->drained && !marker(control));
    } else if (!strcmp(mode,"queued")) {
        /* Deliberately permit exit before our first read. Child remains our
         * unreaped identity until authenticated READY/DRAINED/EOF are drained. */
        usleep(100000);wait_state(&service,1,1);
    } else if (!strcmp(mode,"startup") || !strcmp(mode,"partial")) {
        int64_t end=milliseconds()+1500;
        while(!g->sticky_error && milliseconds()<end)(void)lfbs_step(&service,5);
        CHECK(g->sticky_error==ETIMEDOUT && !g->released);held_source(directory);
        exchange(&service,self,directory,"query","error",log);set_marker(control,1);wait_state(&service,0,1);
    } else {
        wait_state(&service,!strcmp(mode,"wrong-ready")?0:1,0);
        if (!strcmp(mode,"wrong-ready")) {
            int64_t end=milliseconds()+1000;while(!g->sticky_error && milliseconds()<end)(void)lfbs_step(&service,5);
            CHECK(g->sticky_error && !g->ready);set_marker(control,1);
        } else if (!strcmp(mode,"busy")) {
            exchange(&service,self,directory,"close","running",log);CHECK(!g->sticky_error);held_source(directory);
            set_marker(control,1);wait_state(&service,1,1);
            CHECK(!g->released && !g->sticky_error);held_source(directory);
            exchange(&service,self,directory,"query","running",log);set_marker(control,2);
        } else if (!strcmp(mode,"closehang")) {
            exchange(&service,self,directory,"close","running",log);
            int64_t end=milliseconds()+1500;
            while(!g->sticky_error && milliseconds()<end)(void)lfbs_step(&service,5);
            CHECK(g->sticky_error==ETIMEDOUT && !g->wait_valid && !g->released);
            held_source(directory);exchange(&service,self,directory,"query","error",log);
            set_marker(control,1);
        } else {
            if (!strcmp(mode,"status-error"))late_status_error=1;
            if (!strcmp(mode,"partial-public")) {
                exchange(&service,self,directory,"partial-public","running",log);
                exchange(&service,self,directory,"wrong-binding","running",log);
                exchange(&service,self,directory,"query","running",log);CHECK(!g->sticky_error);
            }
            set_marker(control,1);
        }
        wait_state(&service,0,1);
    }
    if (!negative) {
        int64_t end=milliseconds()+1000;while(!g->released && milliseconds()<end)(void)lfbs_step(&service,5);
        CHECK(g->released && !g->sticky_error && g->custody_fd==-1 && g->wait_valid);
        CHECK(WIFEXITED(g->wait_status) && !WEXITSTATUS(g->wait_status) && fake.ready==1 && fake.absence>=2);
        exchange(&service,self,directory,"lost-reply","clean",log);
        exchange(&service,self,directory,"query","clean",log);
        /* This fixture has no outer crypto storage. Explicit FAKE detach
         * declaration precedes RETIRE; no production finalization is implied. */
        fprintf(stderr,"FAKE_OUTER_DETACH mode=%s\n",mode);
        exchange(&service,self,directory,"retire","retired",log);
        exchange(&service,self,directory,"retire","retired",log);
        CHECK(g->retired && !lfbg_endpoint_check(&service.endpoint));
    } else {
        CHECK(g->sticky_error && !g->released && !g->retired && g->wait_valid);
        held_file(directory,"status");
        exchange(&service,self,directory,"query","error",log);
        if (!strcmp(mode,"status-error")) {
            uint8_t bytes[LFG_FRAME_SIZE];struct lfg_message visible;
            CHECK(clean_status_visible && g->custody_fd==-1);
            CHECK(pread(g->status_fd,bytes,sizeof(bytes),0)==sizeof(bytes));
            CHECK(lfg_decode(&visible,bytes,sizeof(bytes))==LFG_OK && lfg_clean_candidate(&visible));
        } else if (g->custody_fd>=0)held_source(directory);
        if (!strcmp(mode,"exit1"))CHECK(WIFEXITED(g->wait_status) && WEXITSTATUS(g->wait_status)==1);
    }
    /* Only quiescent, reaped, dummy resources are finalized by this explicit
     * in-process test owner. This is NOT an error release/production escape. */
    CHECK(service.channel_eof && g->wait_valid);
    fprintf(stderr,"FAKE_FINALIZATION mode=%s worker=%d birth=%llu.%llu wait=%d error=%d released=%d\n",
        mode,worker,(unsigned long long)service.worker.birth_sec,(unsigned long long)service.worker.birth_usec,
        g->wait_status,g->sticky_error,g->released);
    if(g->custody_fd>=0){CHECK(!fsync(g->custody_fd) && !close(g->custody_fd));g->custody_fd=-1;}
    CHECK(!fsync(g->status_fd) && !close(g->status_fd));g->status_fd=-1;
    CHECK(!close(service.progress_fd) && !lfbg_endpoint_close(&service.endpoint));
    CHECK(!close(control) && !close(log));late_status_error=clean_status_visible=initial_status_error=0;++cases;
    printf("{\"case\":\"%s\",\"result\":\"pass\",\"worker_wait\":%d,\"sticky_error\":%d,\"runtime_released\":%s,\"scope\":\"FAKE native outcomes; regular files/dummy children\"}\n",
        mode,g->wait_status,g->sticky_error,g->released?"true":"false");CHECK(!fflush(stdout));
}
int main(int argc,char **argv) {
    char self[PATH_MAX];CHECK(realpath(argv[0],self));
    if(argc==3 && !strcmp(argv[1],"--worker"))return dummy_worker(self,argv[2]);
    if(argc==5 && !strcmp(argv[1],"--client"))return dummy_client(argv[2],argv[3],argv[4]);
    CHECK(argc==2 && getuid()!=0 && getuid()==geteuid() && getgid()==getegid());
    struct stat root;CHECK(!lstat(argv[1],&root) && S_ISDIR(root.st_mode) && root.st_uid==getuid() && (root.st_mode&07777)==0700);
    const char *modes[]={"queued","busy","partial-public","startup","partial","closehang","exit1","wrong-ready","status-error","second-absence-busy","launch-status-error"};
    for(size_t i=0;i<sizeof(modes)/sizeof(modes[0]);++i)run_case(self,argv[1],modes[i]);
    printf("{\"result\":\"pass\",\"checks\":%u,\"cases\":%u,\"scope\":\"user-only FreeBSD guardian service composition; no kernel/LKL/FUSE/mount/crypto\"}\n",checks,cases);return 0;
}
