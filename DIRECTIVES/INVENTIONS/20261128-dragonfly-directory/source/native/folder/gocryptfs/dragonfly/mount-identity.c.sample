/* Caller-only native identity guard for the reviewed namespace workload. */
#ifndef __DragonFly__
#error genuine DragonFly required
#endif
#include <sys/types.h>
#include <sys/stat.h>
#include <sys/mount.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

int main(int argc,char **argv) {
    if(argc!=3 || getuid()!=1300 || geteuid()!=1300 ||
       (strncmp(argv[1],"/var/run/ldf-",13) && strncmp(argv[1],"/tmp/ldfp-",10))) return 77;
    char *end;long number=strtol(argv[2],&end,10);
    if(*end || number<3 || number>65535) return 77;
    struct statfs held,named;struct stat a,b;
    if(fstatfs((int)number,&held) || statfs(argv[1],&named) || fstat((int)number,&a) || lstat(argv[1],&b)) return 1;
    if(a.st_dev!=b.st_dev || a.st_ino!=b.st_ino || memcmp(&held.f_fsid,&named.f_fsid,sizeof(fsid_t)) ||
       strcmp(held.f_fstypename,"fuse") || strcmp(named.f_fstypename,"fuse") ||
       strcmp(held.f_mntonname,argv[1]) || strcmp(named.f_mntonname,argv[1]) ||
       strcmp(held.f_mntfromname,named.f_mntfromname) || held.f_flags&MNT_RDONLY || named.f_flags&MNT_RDONLY) return 1;
    if(strspn(held.f_mntfromname,"abcdefghijklmnopqrstuvwxyz0123456789/-")!=strlen(held.f_mntfromname) ||
       strspn(argv[1],"abcdefghijklmnopqrstuvwxyz0123456789/_-")!=strlen(argv[1])) return 1;
    // Native statfs/fstatfs redact FSID for the login user (vfs_syscalls.c).
    // Use the same positive cached native snapshot as the root broker, then
    // bind it to the held/path inode and device. Omission is never accepted.
    int count=getfsstat(NULL,0,MNT_NOWAIT);
    if(count<0 || count>65536) return 1;
    size_t bytes=(size_t)(count+16)*sizeof(struct statfs);
    struct statfs *rows=calloc(1,bytes);
    if(!rows) return 1;
    count=getfsstat(rows,bytes,MNT_NOWAIT);
    if(count<0 || (size_t)count>bytes/sizeof(*rows)) {free(rows);return 1;}
    int found=0;fsid_t fsid={0};
    for(int i=0;i<count;i++) if(!strcmp(rows[i].f_mntonname,argv[1]) &&
        !strcmp(rows[i].f_mntfromname,held.f_mntfromname) && !strcmp(rows[i].f_fstypename,"fuse") &&
        !(rows[i].f_flags&MNT_RDONLY)) {fsid=rows[i].f_fsid;found++;}
    free(rows);
    if(found!=1 || a.st_dev!=(dev_t)(uint32_t)fsid.val[0]) return 1;
    printf("{\"mount_id\":\"%d:%d\",\"source\":\"%s\",\"fstype\":\"fuse\","
           "\"fsid\":[%d,%d],\"held_and_path_identity_equal\":true,\"readonly\":false}\n",
           fsid.val[0],fsid.val[1],held.f_mntfromname,fsid.val[0],fsid.val[1]);
    return 0;
}
