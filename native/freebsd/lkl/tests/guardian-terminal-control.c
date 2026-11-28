/* SPDX-License-Identifier: MIT
 * Terminal service controls only: regular sources/dummy workers/fake native
 * outcomes. Real FreeBSD credentials, owned waits and kqueue NOTE_EXIT status.
 * No LKL, FUSE, provider, mount, signal or privileged operation is exercised.
 */
#include <unistd.h>
#include <errno.h>
static int terminal_close_failure;
static int terminal_close(int fd) {
    int rc=close(fd);
    if(!rc && terminal_close_failure){terminal_close_failure=0;errno=EIO;return -1;}
    return rc;
}
#define LFBS_FINAL_CLOSE terminal_close
#define main phase_a_main
#include "guardian-service-control.c"
#undef main

static pid_t launch(const char *self,char *const *argv,const char *directory,const char *logname) {
    char name[PATH_MAX];path(name,directory,logname);
    int log=open(name,O_WRONLY|O_CREAT|O_EXCL|O_CLOEXEC,0600);CHECK(log>=0);
    posix_spawn_file_actions_t a;CHECK(!posix_spawn_file_actions_init(&a));
    CHECK(!posix_spawn_file_actions_addopen(&a,0,"/dev/null",O_RDONLY,0));
    CHECK(!posix_spawn_file_actions_adddup2(&a,log,1));
    CHECK(!posix_spawn_file_actions_adddup2(&a,log,2));
    CHECK(!posix_spawn_file_actions_addclosefrom_np(&a,3));
    pid_t child;CHECK(!posix_spawn(&child,self,&a,NULL,argv,environ));
    CHECK(!posix_spawn_file_actions_destroy(&a) && !close(log));return child;
}
static int await_status(pid_t child) {
    int status=0;pid_t got=0;int64_t deadline=milliseconds()+5000;
    while(!got && milliseconds()<deadline){got=waitpid(child,&status,WNOHANG);CHECK(got>=0);if(!got)usleep(1000);}
    CHECK(got==child && (WIFEXITED(status) || WIFSIGNALED(status)));return status;
}
static int await_exit(pid_t child) {
    int status=await_status(child);CHECK(WIFEXITED(status));return WEXITSTATUS(status);
}
static int terminal_service(const char *self,const char *directory,const char *mode) {
    char name[PATH_MAX];path(name,directory,"source");
    int source=open(name,O_RDWR|O_CREAT|O_EXCL|O_NOFOLLOW|O_CLOEXEC,0600);
    CHECK(source>=0 && !ftruncate(source,4096));
    path(name,directory,"status");int status=open(name,O_RDWR|O_CREAT|O_EXCL|O_NOFOLLOW|O_CLOEXEC,0600);CHECK(status>=0);
    path(name,directory,"worker.log");int log=open(name,O_WRONLY|O_CREAT|O_EXCL|O_CLOEXEC,0600);CHECK(log>=0);
    int pair[2];CHECK(!socketpair(AF_LOCAL,SOCK_STREAM|SOCK_CLOEXEC,0,pair));
    CHECK(!lfbg_enable_credentials(pair[0]) && !lfbg_enable_credentials(pair[1]));
    char *argv[]={(char *)self,"--worker","queued",NULL};
    struct lfbg_spawn_inputs in={self,argv,environ,pair[1],source,status,log};pid_t worker;
    CHECK(lfbg_spawn_worker(&in,&worker)==LFBG_SPAWN_STARTED);
    CHECK(!close(pair[1]) && !close(log));
    struct lfg_message bind=binding(source,status,worker,self);
    struct fake_native fake={-1,"queued",0,0};
    struct lfbs_native native={&fake,bind.source_dev,bind.source_ino,fake_ready,fake_absent};
    struct lfbs_service service;
    CHECK(lfbs_begin(&service,&bind,worker,&source,&status,&pair[0],directory,&native)==LFBS_STARTED);
    wait_state(&service,1,1);
    CHECK(service.guardian.released && !service.guardian.sticky_error && service.channel_eof);
    service.terminal_executable_fd=open(self,O_RDONLY|O_NOFOLLOW|O_CLOEXEC);
    CHECK(service.terminal_executable_fd>=3);
    uint8_t held[32];digest(self,held);CHECK(!memcmp(held,bind.component_sha256,sizeof(held)));
    service.terminal_retire=1;
    if(!strcmp(mode,"close-error"))terminal_close_failure=1;
    write_context(directory,&service.guardian.identity);
    int64_t deadline=milliseconds()+7000;
    while(!service.terminal_done && milliseconds()<deadline)(void)lfbs_step(&service,5);
    CHECK(service.terminal_done && service.progress_fd==-1 && service.guardian.status_fd==-1 &&
        service.terminal_executable_fd==-1 && service.endpoint.listener_fd==-1 && service.endpoint.directory_fd==-1);
    if(!strcmp(mode,"missing-ack"))CHECK(service.terminal_error);
    if(!strcmp(mode,"wrong-ack"))CHECK(service.terminal_error==EPROTO);
    if(!strcmp(mode,"close-error"))CHECK(service.terminal_error==EIO && service.guardian.sticky_error==EIO);
    if(!strcmp(mode,"hold-after-ack")) {
        path(name,directory,"release-after-timeout");
        while(access(name,F_OK) && milliseconds()<deadline)usleep(1000);
        CHECK(!access(name,F_OK));
    }
    if(!strcmp(mode,"exit-signal")){CHECK(!service.terminal_error);raise(SIGTERM);CHECK(0);}
    return service.terminal_error || !strcmp(mode,"exit-one")?1:0;
}
static int terminal_client(const char *directory,const char *mode) {
    struct lfg_message identity=read_context(directory),request,reply;
    struct lfbg_process owner;CHECK(!lfbg_process_capture((pid_t)identity.guardian_pid,&owner));
    int dir=open(directory,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);CHECK(dir>=0);
    int fd=socket(AF_LOCAL,SOCK_STREAM|SOCK_CLOEXEC,0);CHECK(fd>=0);
    struct sockaddr_un address={.sun_family=AF_LOCAL};
    memcpy(address.sun_path,LFBG_SOCKET_NAME,sizeof(LFBG_SOCKET_NAME));
    address.sun_len=(uint8_t)(offsetof(struct sockaddr_un,sun_path)+sizeof(LFBG_SOCKET_NAME));
    CHECK(!connectat(dir,fd,(struct sockaddr *)&address,address.sun_len) && !close(dir));
    CHECK(!lfbg_enable_credentials(fd));
    struct lfbg_stream stream;CHECK(!lfbg_stream_init(&stream,fd,&owner,LFBG_PUBLIC_LIVE));
    CHECK(!lfbg_rpc_request(&identity,LFG_RETIRE,&request));
    int64_t deadline;CHECK(!lfbg_deadline(600,&deadline));
    if(!strcmp(mode,"missing-ack") || !strcmp(mode,"wrong-ack")) {
        CHECK(!lfbg_send_until(&stream,&request,deadline) && lfbg_receive_until(&stream,&reply,deadline)==1);
        CHECK(!lfbg_rpc_match(&identity,&request,&reply) && reply.state==LFG_RETIRED);
        if(!strcmp(mode,"wrong-ack")) {
            ++request.source_ino;
            (void)lfbg_send_until(&stream,&request,deadline);
            /* Keep this client live through authentication of the wrong ACK. */
            usleep(100000);
        }
        CHECK(!close(fd));return 0;
    }
    if(!strcmp(mode,"stale-birth")) {
        ++stream.expected.birth_sec;
        CHECK(lfbg_terminal_exchange(&stream,&identity,&request,&reply,deadline)<0 && errno==ESTALE);
        stream.expected=owner;CHECK(!lfbg_rpc_request(&identity,LFG_RETIRE,&request));
    }
    memset(&reply,0x5a,sizeof(reply));struct lfg_message before=reply;
    int rc=lfbg_terminal_exchange(&stream,&identity,&request,&reply,deadline),error=rc?errno:0;
    if(!strcmp(mode,"close-error") || !strcmp(mode,"exit-one") || !strcmp(mode,"exit-signal") || !strcmp(mode,"hold-after-ack")) {
        CHECK(rc<0);
        CHECK(!memcmp(&reply,&before,sizeof(reply)));
        if(!strcmp(mode,"exit-one") || !strcmp(mode,"exit-signal"))CHECK(error==EIO);
        if(!strcmp(mode,"hold-after-ack"))CHECK(error==ETIMEDOUT);
    } else CHECK(!rc && reply.state==LFG_RETIRED && !reply.error);
    CHECK(!close(fd));
    fprintf(stderr,"TERMINAL_EXCHANGE mode=%s outcome=%d error=%d native=FreeBSD-NOTE_EXIT-wait-status\n",mode,rc,error);
    return 0;
}
static void terminal_case(const char *self,const char *root,const char *mode,int sibling) {
    char directory[PATH_MAX],name[PATH_MAX];path(directory,root,mode);CHECK(!mkdir(directory,0700));
    char *service_args[]={(char *)self,"--terminal-service",directory,(char *)mode,NULL};
    pid_t service=launch(self,service_args,directory,"service.log");
    path(name,directory,"client-context");int64_t deadline=milliseconds()+5000;
    while(access(name,F_OK) && milliseconds()<deadline)usleep(1000);
    CHECK(!access(name,F_OK));
    held_file(directory,"status");
    if(sibling) {
        char *client_args[]={(char *)self,"--terminal-client",directory,(char *)mode,NULL};
        CHECK(!await_exit(launch(self,client_args,directory,"client.log")));
    } else CHECK(!terminal_client(directory,mode));
    if(!strcmp(mode,"hold-after-ack")) {
        path(name,directory,"release-after-timeout");
        int fd=open(name,O_WRONLY|O_CREAT|O_EXCL|O_CLOEXEC,0600);CHECK(fd>=0 && !close(fd));
    }
    int native_status=await_status(service),status;
    if(!strcmp(mode,"exit-signal")) {
        CHECK(WIFSIGNALED(native_status) && WTERMSIG(native_status)==SIGTERM);
        status=-SIGTERM;
    } else {
        CHECK(WIFEXITED(native_status));status=WEXITSTATUS(native_status);
        int negative=!strcmp(mode,"close-error") || !strcmp(mode,"exit-one") || !strcmp(mode,"missing-ack") || !strcmp(mode,"wrong-ack");
        CHECK(status==negative);
    }
    path(name,directory,LFBG_SOCKET_NAME);CHECK(access(name,F_OK)<0 && errno==ENOENT);
    path(name,directory,"status");int fd=open(name,O_RDWR|O_NOFOLLOW|O_CLOEXEC);CHECK(fd>=0);
    CHECK(!flock(fd,LOCK_EX|LOCK_NB) && !close(fd));
    ++cases;printf("{\"case\":\"%s\",\"result\":\"pass\",\"guardian_exit\":%d,\"client_is_sibling\":%s,\"scope\":\"dummy workers/fake native outcomes; real terminal IPC and kqueue exit status\"}\n",mode,status,sibling?"true":"false");
    CHECK(!fflush(stdout));
}
int main(int argc,char **argv) {
    char self[PATH_MAX];CHECK(realpath(argv[0],self));
    if(argc==3 && !strcmp(argv[1],"--worker"))return dummy_worker(self,argv[2]);
    if(argc==4 && !strcmp(argv[1],"--terminal-service"))return terminal_service(self,argv[2],argv[3]);
    if(argc==4 && !strcmp(argv[1],"--terminal-client"))return terminal_client(argv[2],argv[3]);
    CHECK(argc==2 && getuid()!=0 && getuid()==geteuid() && getgid()==getegid());
    terminal_case(self,argv[1],"parent",0);
    terminal_case(self,argv[1],"sibling",1);
    terminal_case(self,argv[1],"stale-birth",1);
    terminal_case(self,argv[1],"close-error",1);
    terminal_case(self,argv[1],"exit-one",1);
    terminal_case(self,argv[1],"exit-signal",1);
    terminal_case(self,argv[1],"missing-ack",1);
    terminal_case(self,argv[1],"wrong-ack",1);
    terminal_case(self,argv[1],"hold-after-ack",1);
    printf("{\"result\":\"pass\",\"cases\":%u,\"checks\":%u,\"scope\":\"FreeBSD terminal controls; no real storage admission\"}\n",cases,checks);
    return 0;
}
