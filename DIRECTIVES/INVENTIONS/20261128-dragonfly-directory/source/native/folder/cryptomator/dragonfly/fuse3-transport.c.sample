/* Public FUSE3 adopted-FD feasibility/control; no native mount or privilege. */
#ifndef __DragonFly__
#error native DragonFly required
#endif
#define FUSE_USE_VERSION 317
#include <fuse_lowlevel.h>
#include <vfs/fuse/fuse_abi.h>
#include <sys/socket.h>
#include <sys/uio.h>
#include <errno.h>
#include <fcntl.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define CHECK(c) do {if(!(c)){fprintf(stderr,"FUSE3 check failed line %d errno %d\n",__LINE__,errno);exit(1);}}while(0)
struct observation {int fd,reads,writes,initialized,destroyed,device_eof;unsigned major,minor;};
static ssize_t receive_bytes(int fd,void *data,size_t size,void *userdata) {
    struct observation *o=userdata;CHECK(o && fd==o->fd);o->reads++;
    ssize_t got;do {got=read(fd,data,size);}while(got<0 && errno==EINTR);
    if(got>0) {
        CHECK(got>=(ssize_t)sizeof(struct fuse_in_header));
        struct fuse_in_header header;memcpy(&header,data,sizeof(header));
        CHECK(header.len==(uint32_t)got && header.opcode==FUSE_INIT &&
              got==(ssize_t)(sizeof(header)+sizeof(struct fuse_init_in)));
    }
    if(!got && o->device_eof) {errno=ENODEV;return -1;}
    return got;
}
static ssize_t send_bytes(int fd,struct iovec *iov,int count,void *userdata) {
    struct observation *o=userdata;CHECK(o && fd==o->fd && count>0);o->writes++;
    return writev(fd,iov,count);
}
static void initialized(void *userdata,struct fuse_conn_info *conn) {
    struct observation *o=userdata;CHECK(o);o->initialized++;
    o->major=conn->proto_major;o->minor=conn->proto_minor;
}
static void destroyed(void *userdata) {struct observation *o=userdata;CHECK(o);o->destroyed++;}

int main(int argc,char **arguments) {
    CHECK(getuid()==1300 && geteuid()==1300);
    CHECK(argc==1 || (argc==2 && !strcmp(arguments[1],"--device-eof")));
    int endpoints[2];CHECK(socketpair(AF_UNIX,SOCK_SEQPACKET,0,endpoints)==0);
    struct observation seen={.fd=endpoints[0],.device_eof=argc==2};
    char *argv[]={"dfly-fuse3-transport",NULL};
    struct fuse_args args=FUSE_ARGS_INIT(1,argv);
    struct fuse_lowlevel_ops operations={.init=initialized,.destroy=destroyed};
    struct fuse_session *session=fuse_session_new(&args,&operations,sizeof(operations),&seen);CHECK(session);
    struct fuse_custom_io io={.read=receive_bytes,.writev=send_bytes};
    int status=fuse_session_custom_io(session,&io,sizeof(io),endpoints[0]);
    if(status) {
        printf("{\"status\":\"custom-io-unavailable\",\"uid\":%u,\"euid\":%u,\"return\":%d,\"ENOTSUP\":%d,"
               "\"custom_io_size\":%zu,\"read_offset\":%zu,\"writev_offset\":%zu,\"clone_fd_offset\":%zu}\n",
               getuid(),geteuid(),status,ENOTSUP,sizeof(io),offsetof(struct fuse_custom_io,read),
               offsetof(struct fuse_custom_io,writev),offsetof(struct fuse_custom_io,clone_fd));
        fuse_session_destroy(session);fuse_opt_free_args(&args);
        if(fcntl(endpoints[0],F_GETFD)>=0) {close(endpoints[0]);}
        close(endpoints[1]);
        return 0; // Structured negative prerequisite, never a provider pass.
    }
    struct {
        struct fuse_in_header header;
        struct fuse_init_in body;
    } packet={.header={.len=sizeof(packet),.opcode=FUSE_INIT,.unique=0,.nodeid=1,.uid=1300,.gid=1300},
              .body={.major=FUSE_KERNEL_VERSION,.minor=FUSE_KERNEL_MINOR_VERSION,.max_readahead=65536}};
    CHECK(write(endpoints[1],&packet,sizeof(packet))==(ssize_t)sizeof(packet));
    struct fuse_buf buffer={0};
    int received=fuse_session_receive_buf(session,&buffer);
    CHECK(received==(int)sizeof(packet) && buffer.size==sizeof(packet) && !(buffer.flags&FUSE_BUF_IS_FD));
    fuse_session_process_buf(session,&buffer);free(buffer.mem);
    unsigned char reply[256];ssize_t count=read(endpoints[1],reply,sizeof(reply));
    CHECK(count==(ssize_t)(sizeof(struct fuse_out_header)+sizeof(struct fuse_init_out)));
    struct fuse_out_header header;struct fuse_init_out result;
    memcpy(&header,reply,sizeof(header));memcpy(&result,reply+sizeof(header),sizeof(result));
    CHECK(header.len==count && header.unique==0 && !header.error && result.major==7 && result.max_write>0);
    CHECK(seen.initialized==1 && seen.reads==1 && seen.writes==1 && seen.major==7 && seen.minor==FUSE_KERNEL_MINOR_VERSION);
    close(endpoints[1]);
    int loop=fuse_session_loop(session);
    CHECK(loop==(seen.device_eof ? 0 : -EIO));
    // Mapping endpoint end to the documented device indication yields zero
    // even though no mount existed. Zero loop exit is not unmount authority.
    fuse_session_destroy(session);fuse_opt_free_args(&args);
    errno=0;CHECK(fcntl(endpoints[0],F_GETFD)==-1 && errno==EBADF && seen.destroyed==1);
    printf("{\"status\":\"passed-native-fuse3-custom-io-controls\",\"uid\":%u,\"euid\":%u,"
           "\"custom_io_size\":%zu,\"read_offset\":%zu,\"writev_offset\":%zu,\"clone_fd_offset\":%zu,"
           "\"native_kernel_minor\":%u,\"observed_request_minor\":%u,\"reply_minor\":%u,\"reply_body_bytes\":%zu,"
           "\"zero_id_preserved\":true,\"destroy_once\":true,\"owned_descriptor_closed\":true,"
           "\"unmounted_peer_eof_loop_exit\":%d,\"device_eof_mapping\":%s,\"mounted_provider_qualified\":false}\n",
           getuid(),geteuid(),sizeof(io),offsetof(struct fuse_custom_io,read),offsetof(struct fuse_custom_io,writev),
           offsetof(struct fuse_custom_io,clone_fd),FUSE_KERNEL_MINOR_VERSION,seen.minor,result.minor,sizeof(result),loop,
           seen.device_eof ? "true" : "false");
    return 0;
}
