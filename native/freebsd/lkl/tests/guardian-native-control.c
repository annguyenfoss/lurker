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
int main(int argc,char **argv) {
    CHECK(argc==2 && getuid()!=0 && getuid()==geteuid() && getgid()==getegid());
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
    struct statfs *rows=NULL;int count=lfbn_table(&rows);
    CHECK(count>0 && count<8192 && rows!=NULL);
    char active_source[MNAMELEN];memcpy(active_source,rows[0].f_mntfromname,sizeof(active_source));free(rows);
    char target[PATH_MAX],source[PATH_MAX];
    CHECK(snprintf(target,sizeof(target),"%s/underlay",argv[1])>0 && !mkdir(target,0700));
    CHECK(snprintf(source,sizeof(source),"%s/unused-source",argv[1])>0);
    struct lfbn_watch watch;
    CHECK(!lfbn_init(&watch,target,source) && watch.underlay_fd>=3);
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
