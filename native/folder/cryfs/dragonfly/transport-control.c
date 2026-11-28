/* Actual public libfuse2 callbacks over a native packet socket. No mount/root. */
#ifndef DF_MANAGED_SOURCE
#define DF_MANAGED_SOURCE "managed.c"
#endif
#include DF_MANAGED_SOURCE
#include <sys/socket.h>
#include <poll.h>

#define CHECK(c) do { if(!(c)) {fprintf(stderr,"transport check failed line %d errno %d\n",__LINE__,errno);exit(1);} }while(0)
int main(void) {
    CHECK(getuid()==1300 && geteuid()==1300);
    int sockets[2],ack[2];CHECK(socketpair(AF_UNIX,SOCK_SEQPACKET,0,sockets)==0 && pipe(ack)==0);
    int fd=fcntl(sockets[0],F_DUPFD_CLOEXEC,16),peer=fcntl(sockets[1],F_DUPFD_CLOEXEC,16);
    int ackread=fcntl(ack[0],F_DUPFD_CLOEXEC,16),ackwrite=fcntl(ack[1],F_DUPFD_CLOEXEC,16);
    CHECK(fd>=16 && peer>=16 && ackread>=16 && ackwrite>=16);
    close(sockets[0]);close(sockets[1]);close(ack[0]);close(ack[1]);
    CHECK(dup2(ackwrite,5)==5);close(ackwrite);
    struct channel_state state={0};
    struct fuse_chan_ops channel_ops={.receive=receive_request,.send=send_reply,.destroy=destroy_channel};
    struct fuse_chan *channel=fuse_chan_new(&channel_ops,fd,0x21000,&state);CHECK(channel);
    char *options[]={"cryfs","-o","big_writes",NULL};
    struct fuse_args args=FUSE_ARGS_INIT(3,options);
    struct fuse_operations operations={0};
    struct fuse *fs=fuse_new(channel,&args,&operations,sizeof(operations),NULL);CHECK(fs);
    struct {
        struct fuse_in_header header;
        struct fuse_init_in body;
    } packet={.header={.len=sizeof(packet),.opcode=FUSE_INIT,.unique=0,.nodeid=1,.uid=1300,.gid=1300},
              .body={.major=FUSE_KERNEL_VERSION,.minor=FUSE_KERNEL_MINOR_VERSION,.max_readahead=65536}};
    char buffer[0x21000];
    CHECK(write(peer,&packet,sizeof(packet))==(ssize_t)sizeof(packet));
    int got=receive_request(&channel,buffer,sizeof(buffer));
#ifdef DF_EXPECT_HISTORICAL_GUARD
    CHECK(got==-EPROTO);
    printf("{\"historical_native_zero_init_refusal_reproduced\":true,\"actual_return\":%d,\"uid\":%u}\n",got,getuid());
#else
    CHECK(got==(int)sizeof(packet));
    fuse_session_process(fuse_get_session(fs),buffer,got,channel);
    char reply[256];ssize_t length=read(peer,reply,sizeof(reply));
    CHECK(length==(ssize_t)(sizeof(struct fuse_out_header)+sizeof(struct fuse_init_out)));
    struct fuse_out_header output;memcpy(&output,reply,sizeof(output));
    CHECK(output.len==length && output.unique==0 && output.error==0);
    struct fuse_init_out initialized;memcpy(&initialized,reply+sizeof(output),sizeof(initialized));
    CHECK(initialized.major==FUSE_KERNEL_VERSION && initialized.minor==19 && initialized.minor<=FUSE_KERNEL_MINOR_VERSION && initialized.max_write>0);
    for(size_t i=24;i<sizeof(initialized);i++) CHECK(((const unsigned char *)&initialized)[i]==0);
    struct pollfd wait={ackread,POLLIN,0};CHECK(poll(&wait,1,1000)==1);
    char ready[6];CHECK(read(ackread,ready,sizeof(ready))==6 && !memcmp(ready,"LDFG1\n",6));
    CHECK(atomic_load(&state.init_seen)==1 && atomic_load(&state.init_unique)==0 && atomic_load(&state.init_acknowledged)==1);
    // Duplicate INIT is refused, without mistaking valid unique0 for unseen.
    CHECK(write(peer,&packet,sizeof(packet))==(ssize_t)sizeof(packet));
    CHECK(receive_request(&channel,buffer,sizeof(buffer))==-EPROTO);
    CHECK(write(peer,&packet,8)==8 && receive_request(&channel,buffer,sizeof(buffer))==-EIO);
    packet.header.len=sizeof(packet)-1;
    CHECK(write(peer,&packet,sizeof(packet))==(ssize_t)sizeof(packet));
    CHECK(receive_request(&channel,buffer,sizeof(buffer))==-EIO);
    // An ordinary later successful reply must not produce a second readiness.
    struct fuse_out_header later={.len=sizeof(later),.error=0,.unique=1};
    struct iovec iov={&later,sizeof(later)};
    CHECK(send_reply(channel,&iov,1)==0 && read(peer,reply,sizeof(reply))==(ssize_t)sizeof(later));
    CHECK(poll(&wait,1,50)==0);
    later.len++;
    CHECK(send_reply(channel,&iov,1)==-EIO);
    struct pollfd unread={peer,POLLIN,0};CHECK(poll(&unread,1,50)==0);
    printf("{\"uid\":%u,\"euid\":%u,\"native_zero_init_delivered\":true,\"init_reply_bytes\":%zd,"
           "\"init_reply_body_bytes\":%zu,\"negotiated_minor\":%u,\"native_kernel_minor\":%u,\"extended_fields_zero\":true,"
           "\"readiness_after_reply_once\":true,\"duplicate_init_refused\":true,"
           "\"short_and_bad_length_refused\":true,\"ordinary_reply_no_extra_readiness\":true,\"bad_reply_not_written\":true}\n",
           getuid(),geteuid(),length,sizeof(struct fuse_init_out),initialized.minor,FUSE_KERNEL_MINOR_VERSION);
#endif
    fuse_destroy(fs);fuse_opt_free_args(&args);
    errno=0;CHECK(fcntl(fd,F_GETFD)==-1 && errno==EBADF);
    close(peer);close(ackread);close(5);
    return 0;
}
