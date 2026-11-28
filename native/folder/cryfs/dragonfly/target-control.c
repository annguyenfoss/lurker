/* Ordinary native mount(cwd) and unmount(parent-relative) namespace control. */
#ifndef __DragonFly__
#error native DragonFly required
#endif
#include <sys/types.h>
#include <sys/stat.h>
#include <sys/mount.h>
#include <sys/wait.h>
#include <vfs/nullfs/null.h>
#include <errno.h>
#include <fcntl.h>
#include <grp.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define CHECK(c) do { if (!(c)) { fprintf(stderr,"target control failed line %d errno %d\n",__LINE__,errno); exit(1); } } while(0)

static void drop(void) {
    gid_t group=1300;
    CHECK(setgroups(1,&group)==0 && setresgid(group,group,group)==0 && setresuid(1300,1300,1300)==0);
    uid_t r,e,s; gid_t gr,ge,gs;
    CHECK(getresuid(&r,&e,&s)==0 && r==1300 && e==1300 && s==1300);
    CHECK(getresgid(&gr,&ge,&gs)==0 && gr==1300 && ge==1300 && gs==1300);
    errno=0;CHECK(setuid(0)==-1 && errno==EPERM);
}

static void wait0(pid_t child) {
    int status;CHECK(waitpid(child,&status,0)==child && WIFEXITED(status) && WEXITSTATUS(status)==0);
}

static void refused_rename(const char *source,const char *destination,int overwrite) {
    errno=0;int result=rename(source,destination),error=errno;
    printf("{\"event\":\"target_rename_attempt\",\"source\":\"%s\",\"destination\":\"%s\",\"result\":%d,\"errno\":%d}\n",source,destination,result,error);fflush(stdout);
    CHECK(result==-1 && (error==EBUSY || error==EINVAL || (overwrite && error==ENOENT)));
}

int main(int argc,char **argv) {
    CHECK(argc==2 && getuid()==0 && geteuid()==0);
    CHECK(getenv("SUDO_UID") && !strcmp(getenv("SUDO_UID"),"1300"));
    CHECK(getenv("SUDO_GID") && !strcmp(getenv("SUDO_GID"),"1300"));
    char fixture[4096],parent[4096],retained[4096],again[4096],target[4096],moved[4096],decoy[4096];
    CHECK(strlen(argv[1])<sizeof(fixture));strcpy(fixture,argv[1]);
    char *slash=strrchr(fixture,'/');CHECK(slash && !strcmp(slash+1,"source"));*slash=0;
    CHECK(snprintf(parent,sizeof(parent),"%s/targets",fixture)<(int)sizeof(parent));
    CHECK(snprintf(retained,sizeof(retained),"%s/targets-retained",fixture)<(int)sizeof(retained));
    CHECK(snprintf(again,sizeof(again),"%s/targets-retained-again",fixture)<(int)sizeof(again));
    CHECK(snprintf(target,sizeof(target),"%s/target",retained)<(int)sizeof(target));
    CHECK(snprintf(moved,sizeof(moved),"%s/moved",retained)<(int)sizeof(moved));
    CHECK(snprintf(decoy,sizeof(decoy),"%s/target",parent)<(int)sizeof(decoy));
    int root=open("/",O_RDONLY|O_DIRECTORY|O_CLOEXEC);
    int pfd=open(parent,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    int tfd=openat(pfd,"target",O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    CHECK(root>=0 && pfd>=0 && tfd>=0);
    struct stat accepted,observed;CHECK(fstat(tfd,&accepted)==0 && accepted.st_uid==1300 && !(accepted.st_mode&077));
    CHECK(fchdir(tfd)==0);
    pid_t child=fork();CHECK(child>=0);
    if(!child) {
        CHECK(fchdir(root)==0);close(tfd);close(pfd);close(root);drop();
        CHECK(rename(parent,retained)==0 && mkdir(parent,0700)==0 && mkdir(decoy,0700)==0);_exit(0);
    }
    wait0(child);
    CHECK(stat(".",&observed)==0 && observed.st_dev==accepted.st_dev && observed.st_ino==accepted.st_ino);
    struct null_args args={.target=argv[1]};
    CHECK(mount("null",".",MNT_NOSUID|MNT_NODEV|MNT_NOEXEC,&args)==0);
    CHECK(fchdir(root)==0);
    struct statfs mounted,other;CHECK(statfs(target,&mounted)==0 && !strcmp(mounted.f_fstypename,"null"));
    CHECK(statfs(decoy,&other)==0 && memcmp(&mounted.f_fsid,&other.f_fsid,sizeof(fsid_t)));
    printf("{\"event\":\"target_mount_published\",\"target\":\"%s\",\"cached_target\":\"%s\",\"fsid\":[%d,%d]}\n",target,mounted.f_mntonname,mounted.f_fsid.val[0],mounted.f_fsid.val[1]);fflush(stdout);
    child=fork();CHECK(child>=0);
    if(!child) {
        close(tfd);close(pfd);close(root);drop();
        refused_rename(target,moved,0);refused_rename(decoy,target,1);
        errno=0;CHECK(rmdir(target)==-1 && (errno==EBUSY || errno==EINVAL));
        CHECK(rename(retained,again)==0 && mkdir(retained,0700)==0 && mkdir(target,0700)==0);
        char real[4096];CHECK(snprintf(real,sizeof(real),"%s/target/original",again)<(int)sizeof(real));
        int fd=open(real,O_RDONLY|O_NOFOLLOW);CHECK(fd>=0);char data[8];
        CHECK(read(fd,data,8)==8 && !memcmp(data,"original",8));close(fd);_exit(0);
    }
    wait0(child);
    int ready[2],release[2];CHECK(pipe(ready)==0 && pipe(release)==0);
    child=fork();CHECK(child>=0);
    if(!child) {
        close(ready[0]);close(release[1]);close(tfd);CHECK(fchdir(pfd)==0);close(pfd);close(root);drop();
        CHECK(chdir("target")==0 && write(ready[1],"R",1)==1);char c;
        CHECK(read(release[0],&c,1)==1 && c=='G' && chdir("/")==0);_exit(0);
    }
    close(ready[1]);close(release[0]);char c;CHECK(read(ready[0],&c,1)==1 && c=='R');close(ready[0]);
    CHECK(fchdir(pfd)==0 && statfs("target",&other)==0 && !memcmp(&mounted.f_fsid,&other.f_fsid,sizeof(fsid_t)));
    errno=0;CHECK(unmount("target",0)==-1 && errno==EBUSY);
    CHECK(statfs("target",&other)==0 && !memcmp(&mounted.f_fsid,&other.f_fsid,sizeof(fsid_t)));
    CHECK(write(release[1],"G",1)==1);close(release[1]);wait0(child);
    CHECK(unmount("target",0)==0);
    CHECK(fstatat(pfd,"target",&observed,AT_SYMLINK_NOFOLLOW)==0 && observed.st_dev==accepted.st_dev && observed.st_ino==accepted.st_ino);
    CHECK(statfs("target",&other)==0 && memcmp(&mounted.f_fsid,&other.f_fsid,sizeof(fsid_t)));
    CHECK(fchdir(root)==0);close(tfd);close(pfd);close(root);
    printf("{\"status\":\"passed-native-held-target-namespace\",\"caller_uid\":1300,\"prepublication_ancestor_replacement\":true,\"mounted_root_rename_and_remove_refused\":true,\"postpublication_ancestor_replacement\":true,\"caller_read\":true,\"busy_refused_fsid_retained\":true,\"parent_relative_normal_unmount\":true}\n");
}
