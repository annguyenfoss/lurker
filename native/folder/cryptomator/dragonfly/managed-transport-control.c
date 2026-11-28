/* Exercise the production FUSE3 callbacks with public library API, no mount. */
#include "managed.c"
#include <sys/socket.h>
#include <poll.h>
#define CHECK(c) do {if(!(c)){fprintf(stderr,"FUSE3 managed check line %d errno %d\n",__LINE__,errno);exit(1);}}while(0)
static int initialized_count,destroyed_count;
static void init_control(void *data,struct fuse_conn_info *connection) {
    CHECK(data==&state && connection->proto_major==7 && connection->proto_minor==28);initialized_count++;
}
static void destroy_control(void *data) {CHECK(data==&state);destroyed_count++;}
int main(void) {
    CHECK(getuid()!=0 && geteuid()==getuid());
    int sockets[2],ack[2];CHECK(socketpair(AF_UNIX,SOCK_SEQPACKET,0,sockets)==0 && pipe(ack)==0);
    int fd=fcntl(sockets[0],F_DUPFD_CLOEXEC,16),peer=fcntl(sockets[1],F_DUPFD_CLOEXEC,16);
    int reader=fcntl(ack[0],F_DUPFD_CLOEXEC,16),writer=fcntl(ack[1],F_DUPFD_CLOEXEC,16);
    CHECK(fd>=16 && peer>=16 && reader>=16 && writer>=16);
    close(sockets[0]);close(sockets[1]);close(ack[0]);close(ack[1]);
    CHECK(dup2(fd,3)==3 && dup2(writer,5)==5);close(fd);close(writer);
    char *argv[]={"dfly-managed-control",NULL};struct fuse_args args=FUSE_ARGS_INIT(1,argv);
    struct fuse_lowlevel_ops operations={.init=init_control,.destroy=destroy_control};
    struct fuse_session *session=fuse_session_new(&args,&operations,sizeof(operations),&state);CHECK(session);
    struct fuse_custom_io io={.read=receive_request,.writev=send_reply};
    CHECK(fuse_session_custom_io(session,&io,sizeof(io),3)==0);
    struct {struct fuse_in_header header;struct fuse_init_in body;} packet={
        .header={.len=sizeof(packet),.opcode=FUSE_INIT,.unique=0,.nodeid=1,.uid=getuid(),.gid=getgid()},
        .body={.major=FUSE_KERNEL_VERSION,.minor=FUSE_KERNEL_MINOR_VERSION,.max_readahead=65536}};
    CHECK(write(peer,&packet,sizeof(packet))==(ssize_t)sizeof(packet));
    struct fuse_buf buffer={0};CHECK(fuse_session_receive_buf(session,&buffer)==(int)sizeof(packet));
    fuse_session_process_buf(session,&buffer);free(buffer.mem);
    unsigned char bytes[256];ssize_t count=read(peer,bytes,sizeof(bytes));
    CHECK(count==(ssize_t)(sizeof(struct fuse_out_header)+sizeof(struct fuse_init_out)));
    struct fuse_out_header header;memcpy(&header,bytes,sizeof(header));
    CHECK(header.unique==0 && header.error==0 && header.len==count && initialized_count==1);
    struct pollfd wait={reader,POLLIN,0};CHECK(poll(&wait,1,1000)==1);
    char ready[6];CHECK(read(reader,ready,6)==6 && !memcmp(ready,"LDFG1\n",6));
    CHECK(atomic_load(&state.init_acknowledged)==1 && atomic_load(&state.init_seen)==1);
    CHECK(write(peer,&packet,sizeof(packet))==(ssize_t)sizeof(packet));
    errno=0;CHECK(receive_request(3,bytes,sizeof(bytes),NULL)==-1 && errno==EPROTO);
    CHECK(write(peer,&packet,8)==8);errno=0;
    CHECK(receive_request(3,bytes,sizeof(bytes),NULL)==-1 && errno==EIO);
    packet.header.len--;CHECK(write(peer,&packet,sizeof(packet))==(ssize_t)sizeof(packet));
    errno=0;CHECK(receive_request(3,bytes,sizeof(bytes),NULL)==-1 && errno==EIO);
    struct fuse_out_header ordinary={.len=sizeof(ordinary),.unique=1};
    struct iovec vector={&ordinary,sizeof(ordinary)};
    CHECK(send_reply(3,&vector,1,NULL)==(ssize_t)sizeof(ordinary));
    CHECK(read(peer,bytes,sizeof(bytes))==(ssize_t)sizeof(ordinary) && poll(&wait,1,50)==0);
    ordinary.len++;errno=0;
    CHECK(send_reply(3,&vector,1,NULL)==-1 && errno==EIO && atomic_load(&state.uncertain));
    struct pollfd unread={peer,POLLIN,0};CHECK(poll(&unread,1,50)==0);
    close(peer);errno=0;CHECK(receive_request(3,bytes,sizeof(bytes),NULL)==-1 && errno==EIO);
    CHECK(atomic_load(&state.loop_ended) && atomic_load(&state.terminal_error)==0 && !can_dispose(&state,0));
    CHECK(dfly_fuse_destroy((void *)(uintptr_t)0x1234)==-EBUSY);
    fuse_session_destroy(session);fuse_opt_free_args(&args);
    errno=0;CHECK(fcntl(3,F_GETFD)==-1 && errno==EBADF && destroyed_count==1);
    close(reader);close(5);
    printf("{\"uid\":%u,\"euid\":%u,\"native_init_zero_delivered\":true,\"reply_body_bytes\":%zu,"
           "\"readiness_once_after_delivery\":true,\"duplicate_and_bad_frames_refused\":true,"
           "\"bad_reply_not_written\":true,\"raw_eof_not_authority\":true,\"premature_disposal_refused\":true,"
           "\"destroy_once_and_owned_fd_closed\":true,\"mounted\":false}\n",getuid(),geteuid(),sizeof(struct fuse_init_out));
    return 0;
}
