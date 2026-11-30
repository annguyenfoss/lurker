/* Normal close of exactly two failed dummy null-mount controls. No FUSE I/O. */
#ifndef __DragonFly__
#error native DragonFly required
#endif
#include <sys/types.h>
#include <sys/stat.h>
#include <sys/mount.h>
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#define CHECK(c) do { if (!(c)) { fprintf(stderr,"target reconcile failed line %d errno %d\n",__LINE__,errno); exit(1); } } while(0)
int main(int argc,char **argv) {
    (void)argv;CHECK(argc==1 && getuid()==0 && geteuid()==0);
    CHECK(getenv("SUDO_UID") && !strcmp(getenv("SUDO_UID"),"1300"));
    const char *fixtures[]={
        "/home/adjutant/.cache/lurker/host-finish-20261128-dragonflybsd/namespace-20261128T120010Z-767132d8-dragonflybsd",
        "/tmp/ldt-74zuwla9"
    };
    const int expected[2][2]={{7,1},{-1990000602,8}};
    for(size_t i=0;i<2;i++) {
        char target[4096],source[4096];
        CHECK(snprintf(target,sizeof(target),"%s/targets-retained/target",fixtures[i])<(int)sizeof(target));
        CHECK(snprintf(source,sizeof(source),"%s/source",fixtures[i])<(int)sizeof(source));
        struct stat original,alias;struct statfs mounted,after;
        CHECK(stat(source,&original)==0 && original.st_uid==1300 && !(original.st_mode&077));
        CHECK(stat(target,&alias)==0 && alias.st_dev==original.st_dev && alias.st_ino==original.st_ino);
        CHECK(statfs(target,&mounted)==0 && !strcmp(mounted.f_fstypename,"null") && mounted.f_fsid.val[0]==expected[i][0] && mounted.f_fsid.val[1]==expected[i][1]);
        CHECK(unmount(target,0)==0);
        CHECK(statfs(target,&after)==0 && memcmp(&mounted.f_fsid,&after.f_fsid,sizeof(fsid_t)));
        printf("{\"event\":\"failed_dummy_target_normally_unmounted\",\"target\":\"%s\",\"fsid\":[%d,%d],\"unmount\":0}\n",target,expected[i][0],expected[i][1]);fflush(stdout);
    }
    printf("{\"status\":\"recorded-normal-close-of-both-failed-dummy-null-targets\"}\n");
}
