/* SPDX-License-Identifier: MIT
 * Actual FreeBSD cached-table/self-image/held-underlay controls. Inject only
 * userspace query results for incomplete/error/duplicate table rejection.
 * No LKL, FUSE, provider, mounted-root mutation or completion proof is claimed.
 */
#include <sys/param.h>
#include <sys/mount.h>
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int fault;
static int native_query(struct statfs *rows,long bytes,int mode) {
    if(fault==1){errno=EIO;return -1;}
    if(fault==2 && !rows)return 8192;
    int n=getfsstat(rows,bytes,mode);
    if(rows && n>1 && fault==3)return n-1;
    if(rows && n>1 && fault==4)rows[n-1]=rows[0];
    return n;
}
#define LFBN_GETFSSTAT native_query
#include "../guardian-launch.h"
static unsigned checks;
#define CHECK(x) do{++checks;if(!(x)){fprintf(stderr,"check%u line%u %s errno=%d\n",checks,__LINE__,#x,errno);exit(90);}}while(0)
static void provider_path_controls(void) {
    const char *valid[]={"/dev/md0","/dev/md42","/dev/md2147483647",
        "/dev/md0.eli","/dev/da1p1.eli","/dev/vtbd2p1.eli","/dev/ada1.eli"};
    const char *invalid[]={"/dev/md","/dev/md00","/dev/md01","/dev/md-1",
        "/dev/md2147483648","/dev/md9999999999999999999999999",
        "/dev/md0/volume","/dev/md0x","/dev/da1p1","/tmp/md0",
        "/dev/.eli","/dev/../md0.eli","/dev/gpt/data.eli","/dev/-disk.eli"};
    for(size_t i=0;i<sizeof(valid)/sizeof(valid[0]);++i)CHECK(!lfbd_provider_path(valid[i]));
    for(size_t i=0;i<sizeof(invalid)/sizeof(invalid[0]);++i)CHECK(lfbd_provider_path(invalid[i])<0 && errno==EPERM);
}
static void persisted_binding_controls(void) {
    struct lfg_message expected={.kind=LFG_REPLY,.state=LFG_RUNNING,
        .required_checks=LFG_C_ALL,.uid=1300,.guardian_pid=123,.guardian_birth_sec=1234,
        .worker_pid=124,.worker_birth_sec=1234,.status_dev=1,.status_ino=2,
        .source_dev=3,.source_ino=4,.source_size=512,.source_rdev=7,
        .source_kind=LFG_SOURCE_CHAR_PROVIDER,.filesystem=2,.source_logical_sector=512,
        .native_id={1,2,3,4},.sequence=1};
    memset(expected.session_nonce,1,sizeof(expected.session_nonce));
    memset(expected.request_nonce,2,sizeof(expected.request_nonce));
    memset(expected.boot_id,3,sizeof(expected.boot_id));
    memset(expected.component_sha256,4,sizeof(expected.component_sha256));
    CHECK(lfg_validate(&expected)==LFG_OK && !lfbd_expected_match(&expected,&expected));
    struct lfg_message current=expected;
    current.state=LFG_RELEASED_CLEAN;current.flags=LFG_F_ALL;
    current.completed_checks=LFG_C_ALL;current.wait_kind=LFG_WAIT_EXITED;
    current.sequence=27;memset(current.request_nonce,8,sizeof(current.request_nonce));
    CHECK(lfg_validate(&current)==LFG_OK && !lfbd_expected_match(&expected,&current));
    uint8_t encoded[LFG_FRAME_SIZE];CHECK(lfg_encode(encoded,sizeof(encoded),&expected)==LFG_OK);
    /* Every byte belonging to the persisted immutable binding is fenced. */
    const unsigned offsets[]={40,55,71,88,103,104,111,112,119,120,127,128,135,
        136,143,144,151,152,159,160,167,168,175,176,183,184,191,192,199,200,207,
        208,211,212,215,216,223,224,231,232,239,240,247,248,279,304,307,308,311};
    for(size_t i=0;i<sizeof(offsets)/sizeof(offsets[0]);++i) {
        uint8_t changed[LFG_FRAME_SIZE];memcpy(changed,encoded,sizeof(changed));changed[offsets[i]]^=1;
        struct lfg_message foreign;
        CHECK(lfg_decode(&foreign,changed,sizeof(changed))!=LFG_OK || lfbd_expected_match(&expected,&foreign)<0);
    }
    CHECK(lfbd_expected_match(&current,&current)<0); /* completion cannot seed new authority */
    struct lfg_message request=expected,ack;
    request.kind=LFG_HELLO;request.state=LFG_REQUEST;request.sequence=2;
    request.native_id[0]=request.native_id[1]=0;
    ack=request;ack.kind=LFG_REPLY;ack.state=LFG_STARTING;
    CHECK(!lfbw_mount_match(&request,&ack));
    struct lfg_message changed=ack;
    changed.request_nonce[0]^=1;CHECK(lfbw_mount_match(&request,&changed)<0);
    changed=ack;changed.sequence=3;CHECK(lfbw_mount_match(&request,&changed)<0);
    changed=ack;changed.wait_kind=LFG_WAIT_EXITED;CHECK(lfbw_mount_match(&request,&changed)<0);
    changed=ack;changed.state=LFG_RUNNING;CHECK(lfbw_mount_match(&request,&changed)<0);
    changed=ack;changed.native_id[0]=1;CHECK(lfbw_mount_match(&request,&changed)<0);
    changed=ack;changed.source_ino++;CHECK(lfbw_mount_match(&request,&changed)<0);
    changed=ack;changed.component_sha256[0]^=1;CHECK(lfbw_mount_match(&request,&changed)<0);
    struct lfg_message missing=request;missing.worker_pid=0;
    changed=missing;changed.kind=LFG_REPLY;changed.state=LFG_STARTING;
    CHECK(lfbw_mount_match(&missing,&changed)<0);
    CHECK(lfbw_request_native_mount()<0 && errno==EPERM && !lfbw.mount_requested);
    CHECK(lfbw_await_native_mount()<0 && errno==EPERM && !lfbw.mount_acknowledged);
    for(unsigned variant=0;variant<4;++variant) {
        int pipefd[2];CHECK(!pipe(pipefd));
        size_t length=variant==1?LFG_FRAME_SIZE-1:LFG_FRAME_SIZE;
        uint8_t saved=encoded[0];if(variant==2)encoded[0]^=1;
        CHECK(write(pipefd[1],encoded,length)==(ssize_t)length);
        if(variant==3)CHECK(write(pipefd[1],"x",1)==1);
        CHECK(!close(pipefd[1]));
        struct lfg_message result;memset(&result,0xa5,sizeof(result));
        struct lfg_message unchanged=result;
        int rc=lfbd_read_expected(pipefd[0],&result);
        CHECK(variant?rc<0 && !memcmp(&result,&unchanged,sizeof(result)):
                      !rc && !lfbd_expected_match(&expected,&result));
        CHECK(!close(pipefd[0]));encoded[0]=saved;
    }
}
int main(int argc,char **argv) {
    CHECK(argc==2 && getuid()!=0 && getuid()==geteuid() && getgid()==getegid());
    provider_path_controls();
    persisted_binding_controls();
    struct lfbw_executable self;
    CHECK(!lfbw_self(&self) && self.fd>=3);
    char hex[65];CHECK(SHA256_File(self.path,hex)!=NULL);
    for(unsigned i=0;i<32;++i){unsigned byte;CHECK(sscanf(hex+2*i,"%2x",&byte)==1 && self.sha256[i]==byte);}
    CHECK(!close(self.fd));
    uid_t parsed=0;
    CHECK(!lfbw_uid("1300",&parsed) && parsed==1300);
    const char *invalid[]={"", "0", "-1", "+1300", "13x", "4294967295", "4294967296"};
    for(size_t i=0;i<sizeof(invalid)/sizeof(invalid[0]);++i) {
        parsed=77;CHECK(lfbw_uid(invalid[i],&parsed)<0 && parsed==77);
    }
    CHECK(lfbw_drop("1300")<0); /* ordinary callers cannot enter the root drop path */
    int native_fuse=open("/dev/fuse",O_RDWR|O_CLOEXEC);
    CHECK(native_fuse>=0 && !lfbg_native_fuse_fd(native_fuse));
    pid_t forbidden=77;
    CHECK(lfbg_spawn_worker_native(NULL,native_fuse,&forbidden)==LFBG_SPAWN_FAILED && forbidden==-1 && errno==EPERM);
    CHECK(!close(native_fuse));
    int not_fuse=open("/dev/null",O_RDWR|O_CLOEXEC);
    CHECK(not_fuse>=0 && lfbg_native_fuse_fd(not_fuse)<0 && errno==ENOTTY);
    CHECK(!close(not_fuse));
    struct statfs *rows=NULL;int count=lfbn_table(&rows);
    CHECK(count>0 && count<8192 && rows!=NULL);
    char active_source[MNAMELEN];memcpy(active_source,rows[0].f_mntfromname,sizeof(active_source));free(rows);
    char target[PATH_MAX],source[PATH_MAX];
    CHECK(snprintf(target,sizeof(target),"%s/underlay",argv[1])>0 && !mkdir(target,0700));
    CHECK(snprintf(source,sizeof(source),"%s/unused-source",argv[1])>0);
    struct lfbn_watch watch;
    CHECK(!lfbn_init(&watch,target,source) && watch.underlay_fd>=3);
    CHECK(lfbd_target_parent(target)<0); /* writable /tmp ancestry cannot authorize a root mount */
    CHECK(!lfbd_target_parent("/usr/local"));
    struct lfbd_native_mount mounting={.watch=&watch,.helper=-1};
    struct lfg_message incomplete={0};
    CHECK(lfbd_mount_ready(&mounting,&incomplete,&incomplete)<0 && errno==EPROTO);
    CHECK(lfbd_mount_absent(&mounting,&incomplete)<0 && errno==EPROTO);
    mounting.requested=mounting.wait_valid=1;
    CHECK(lfbd_mount_ready(&mounting,&incomplete,&incomplete)<0 && errno==EPROTO);
    mounting.acknowledged=1;mounting.wait_status=1<<8;
    CHECK(lfbd_mount_ready(&mounting,&incomplete,&incomplete)<0 && errno==EPROTO);
    CHECK(!lfbn_before(&watch));
    CHECK(lfbn_capture(&watch)==LFGR_BUSY && !watch.captured);
    CHECK(lfbn_gone(&watch)==LFGR_BUSY);
    struct lfg_message identity={0};CHECK(lfbn_absent(&watch,&identity)==LFGR_BUSY);
    for(fault=1;fault<=4;++fault) {
        struct statfs *unchanged=(void *)1;
        CHECK(lfbn_table(&unchanged)<0 && unchanged==(void *)1);
        CHECK(errno==(fault==1?EIO:EAGAIN));
    }
    fault=0;
    char saved[MNAMELEN];memcpy(saved,watch.source,sizeof(saved));
    memcpy(watch.source,active_source,sizeof(watch.source));
    CHECK(lfbn_before(&watch)==LFGR_BUSY);memcpy(watch.source,saved,sizeof(saved));
    /* Deliberately fake capture solely to reach the post-absence underlay
     * replacement fence. This is not a native mounted-storage pass. */
    watch.captured=1;watch.mount.f_fsid.val[0]=0x12345678;watch.mount.f_fsid.val[1]=0x23456789;
    CHECK(!chmod(target,0755));
    CHECK(lfbn_gone(&watch)<0 && errno==ESTALE);
    CHECK(!chmod(target,0700));
    CHECK(!lfbn_close(&watch) && watch.underlay_fd==-1);
    printf("{\"result\":\"pass\",\"checks\":%u,\"scope\":\"actual native cached table, held underlay and self image; injected userspace query faults; no mounted completion\"}\n",checks);
    return 0;
}
