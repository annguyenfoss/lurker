/* SPDX-License-Identifier: MIT
 * Native FreeBSD mount identity for the guardian and its real worker.
 * Cached getfsstat avoids entering a live FUSE filesystem. Raw before/after
 * counts must equal the copied table: busy/skipped/truncated inventories fail.
 * Native absence remains only one prerequisite alongside live worker drain,
 * actual owned wait, held source validation and checked provider release.
 */
#ifndef LURKER_FREEBSD_LKL_GUARDIAN_NATIVE_H
#define LURKER_FREEBSD_LKL_GUARDIAN_NATIVE_H
#include "guardian-service.h"
#include <sys/mount.h>

struct lfbn_watch {
    char target[PATH_MAX],source[MNAMELEN];
    int underlay_fd,captured;
    uid_t owner,mount_owner;
    int require_nosuid;
    struct stat underlay;
    struct statfs mount;
};
#ifndef LFBN_GETFSSTAT
#define LFBN_GETFSSTAT getfsstat
#endif

static inline int lfbn_table(struct statfs **out) {
    enum { LIMIT=8192 };
    int jailed=0;size_t jail_length=sizeof(jailed);
    if(sysctlbyname("security.jail.jailed",&jailed,&jail_length,NULL,0)<0)return -1;
    if(jail_length!=sizeof(jailed) || jailed){errno=EPERM;return -1;}
    int before=LFBN_GETFSSTAT(NULL,0,MNT_NOWAIT);
    if(before<0)return -1;
    if(!before || before>=LIMIT){errno=EAGAIN;return -1;}
    struct statfs *rows=calloc((size_t)before+1,sizeof(*rows));
    if(!rows)return -1;
    int count=LFBN_GETFSSTAT(rows,((size_t)before+1)*sizeof(*rows),MNT_NOWAIT);
    int error=errno,after=LFBN_GETFSSTAT(NULL,0,MNT_NOWAIT),after_error=errno;
    if(count!=before || after!=before){free(rows);errno=count<0?error:after<0?after_error:EAGAIN;return -1;}
    for(int i=0;i<count;++i) {
        if(!memchr(rows[i].f_mntonname,0,sizeof(rows[i].f_mntonname)) ||
            !memchr(rows[i].f_mntfromname,0,sizeof(rows[i].f_mntfromname)) ||
            !memchr(rows[i].f_fstypename,0,sizeof(rows[i].f_fstypename))) {
            free(rows);errno=EPROTO;return -1;
        }
        for(int j=0;j<i;++j)
            if(!memcmp(&rows[i].f_fsid,&rows[j].f_fsid,sizeof(fsid_t)) ||
                !strcmp(rows[i].f_mntonname,rows[j].f_mntonname)) {
                free(rows);errno=EAGAIN;return -1;
            }
    }
    *out=rows;return count;
}
static inline int lfbn_init_owner(struct lfbn_watch *w,const char *target,const char *source,uid_t owner) {
    if(!w || !target || !source || !*source || strlen(source)>=sizeof(w->source)) {
        errno=EINVAL;return -1;
    }
    if(getuid()!=owner && getuid()!=0){errno=EPERM;return -1;}
    memset(w,0,sizeof(*w));w->underlay_fd=-1;w->owner=w->mount_owner=owner;
    if(!realpath(target,w->target) || strcmp(target,w->target)) {errno=EPERM;return -1;}
    memcpy(w->source,source,strlen(source)+1);
    w->underlay_fd=open(target,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    if(w->underlay_fd<0)return -1;
    if(fstat(w->underlay_fd,&w->underlay)<0)return -1;
    if(!S_ISDIR(w->underlay.st_mode) || w->underlay.st_uid!=owner ||
        (w->underlay.st_mode&07777)!=0700) {errno=EPERM;return -1;}
    return 0;
}
static inline int lfbn_init(struct lfbn_watch *w,const char *target,const char *source) {
    return lfbn_init_owner(w,target,source,getuid());
}
static inline int lfbn_before(const struct lfbn_watch *w) {
    struct statfs *rows=NULL;int count=lfbn_table(&rows);
    if(count<0)return -1;
    int rc=0;
    for(int i=0;i<count;++i)
        if(!strcmp(rows[i].f_mntonname,w->target) ||
            !strcmp(rows[i].f_mntfromname,w->source)){rc=LFGR_BUSY;break;}
    free(rows);return rc;
}
static inline int lfbn_capture(struct lfbn_watch *w) {
    struct statfs *rows=NULL;int count=lfbn_table(&rows),matches=0;
    if(count<0)return -1;
    for(int i=0;i<count;++i) {
        if(strcmp(rows[i].f_mntonname,w->target))continue;
        ++matches;
        if(strcmp(rows[i].f_fstypename,"fusefs") ||
            strcmp(rows[i].f_mntfromname,w->source) ||
            rows[i].f_owner!=w->mount_owner || (rows[i].f_flags&MNT_RDONLY) ||
            (w->require_nosuid && !(rows[i].f_flags&MNT_NOSUID)) ||
            (!rows[i].f_fsid.val[0] && !rows[i].f_fsid.val[1]) ||
            (w->captured && memcmp(&w->mount.f_fsid,&rows[i].f_fsid,sizeof(fsid_t)))) {
            free(rows);errno=ESTALE;return -1;
        }
        w->mount=rows[i];
    }
    free(rows);
    if(matches>1){errno=ESTALE;return -1;}
    if(!matches)return LFGR_BUSY;
    w->captured=1;return 0;
}
static inline int lfbn_gone(const struct lfbn_watch *w) {
    if(!w->captured)return LFGR_BUSY;
    struct statfs *rows=NULL;int count=lfbn_table(&rows),rc=0;
    if(count<0)return -1;
    for(int i=0;i<count;++i) {
        if(!memcmp(&rows[i].f_fsid,&w->mount.f_fsid,sizeof(fsid_t)) ||
            !strcmp(rows[i].f_mntfromname,w->source)){rc=LFGR_BUSY;break;}
        if(!strcmp(rows[i].f_mntonname,w->target)){errno=ESTALE;rc=-1;break;}
    }
    free(rows);if(rc)return rc;
    int fd=open(w->target,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    if(fd<0)return -1;
    struct stat now,held;int error=0;
    if(fstat(fd,&now)<0 || fstat(w->underlay_fd,&held)<0)error=errno;
    else if(now.st_dev!=w->underlay.st_dev || now.st_ino!=w->underlay.st_ino ||
        now.st_uid!=w->underlay.st_uid || now.st_mode!=w->underlay.st_mode ||
        held.st_dev!=now.st_dev || held.st_ino!=now.st_ino ||
        held.st_uid!=now.st_uid || held.st_mode!=now.st_mode)error=ESTALE;
    if(close(fd)<0 && !error)error=errno;
    if(error){errno=error;return -1;}return 0;
}
static inline int lfbn_ready(void *context,const struct lfg_message *expected,
                            const struct lfg_message *observed) {
    struct lfbn_watch *w=context;
    if(expected->native_id[2]!=(uint64_t)w->underlay.st_dev ||
        expected->native_id[3]!=(uint64_t)w->underlay.st_ino ||
        observed->native_id[2]!=expected->native_id[2] ||
        observed->native_id[3]!=expected->native_id[3]) {errno=ESTALE;return -1;}
    int captured=lfbn_capture(w);
    if(captured<0)return -1;
    if(captured>0){errno=EAGAIN;return -1;}
    if(observed->native_id[0]!=(uint32_t)w->mount.f_fsid.val[0] ||
        observed->native_id[1]!=(uint32_t)w->mount.f_fsid.val[1]) {
        errno=ESTALE;return -1;
    }
    return 0;
}
static inline int lfbn_absent(void *context,const struct lfg_message *identity) {
    struct lfbn_watch *w=context;
    if(!w->captured)return LFGR_BUSY;
    if(identity->native_id[0]!=(uint32_t)w->mount.f_fsid.val[0] ||
        identity->native_id[1]!=(uint32_t)w->mount.f_fsid.val[1] ||
        identity->native_id[2]!=(uint64_t)w->underlay.st_dev ||
        identity->native_id[3]!=(uint64_t)w->underlay.st_ino) {errno=ESTALE;return -1;}
    return lfbn_gone(w);
}
static inline int lfbn_close(struct lfbn_watch *w) {
    int fd=w->underlay_fd;w->underlay_fd=-1;
    return fd<0?0:close(fd);
}
#endif
