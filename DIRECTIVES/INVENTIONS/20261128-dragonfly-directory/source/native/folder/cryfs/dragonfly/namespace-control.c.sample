/* Native null-mount source anchoring control. No crypto, kernel or FUSE changes. */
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

#define CHECK(c) do { if (!(c)) { fprintf(stderr,"namespace control failed line %d errno %d\n",__LINE__,errno); exit(1); } } while(0)

static int anchored(const char *path) {
    CHECK(path[0]=='/' && strlen(path)<4096);
    char copy[4096], *save;
    strcpy(copy,path+1);
    int parent=open("/",O_RDONLY|O_DIRECTORY|O_CLOEXEC); CHECK(parent>=0);
    for(char *part=strtok_r(copy,"/",&save); part; part=strtok_r(NULL,"/",&save)) {
        CHECK(strcmp(part,".") && strcmp(part,".."));
        int next=openat(parent,part,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
        CHECK(next>=0); close(parent); parent=next;
    }
    return parent;
}

static void drop(uid_t uid) {
    gid_t group=uid;
    CHECK(setgroups(1,&group)==0 && setresgid(group,group,group)==0 && setresuid(uid,uid,uid)==0);
    uid_t r,e,s; gid_t gr,ge,gs;
    CHECK(getresuid(&r,&e,&s)==0 && r==uid && e==uid && s==uid);
    CHECK(getresgid(&gr,&ge,&gs)==0 && gr==group && ge==group && gs==group);
    errno=0; CHECK(setuid(0)==-1 && errno==EPERM);
}

static void wait0(pid_t child) {
    int status; CHECK(waitpid(child,&status,0)==child && WIFEXITED(status) && WEXITSTATUS(status)==0);
}

int main(int argc,char **argv) {
    CHECK(argc==2 && getuid()==0 && geteuid()==0);
    CHECK(getenv("SUDO_UID") && !strcmp(getenv("SUDO_UID"),"1300"));
    CHECK(getenv("SUDO_GID") && !strcmp(getenv("SUDO_GID"),"1300"));
    int source=anchored(argv[1]);
    struct stat accepted,observed;
    CHECK(fstat(source,&accepted)==0 && accepted.st_uid==1300 && (accepted.st_mode&077)==0);
    char state[]="/var/run/ldn-XXXXXXXX"; CHECK(mkdtemp(state));
    CHECK(chmod(state,0711)==0);
    char alias[100]; CHECK(snprintf(alias,sizeof(alias),"%s/source",state)<(int)sizeof(alias));
    CHECK(mkdir(alias,0000)==0);
    printf("{\"event\":\"namespace_state\",\"state\":\"%s\",\"source_dev\":%llu,\"source_ino\":%llu}\n",state,
           (unsigned long long)accepted.st_dev,(unsigned long long)accepted.st_ino); fflush(stdout);
    int root=open("/",O_RDONLY|O_DIRECTORY|O_CLOEXEC); CHECK(root>=0);
    CHECK(fchdir(source)==0);
    struct null_args args={.target="."};
    CHECK(mount("null",alias,MNT_NOSUID|MNT_NODEV|MNT_NOEXEC,&args)==0);
    CHECK(fchdir(root)==0);
    struct statfs mounted; CHECK(statfs(alias,&mounted)==0 && !strcmp(mounted.f_fstypename,"null"));
    CHECK(stat(alias,&observed)==0 && observed.st_dev==accepted.st_dev && observed.st_ino==accepted.st_ino);
    pid_t child=fork(); CHECK(child>=0);
    if(!child) {
        close(source); close(root); drop(1300);
        // Native null mounts refuse renaming the actual mounted source. Test
        // replacement of its caller-controlled ancestor independently.
        char renamed[4096]; CHECK(snprintf(renamed,sizeof(renamed),"%s-retained",argv[1])<(int)sizeof(renamed));
        errno=0; CHECK(rename(argv[1],renamed)==-1 && errno==EINVAL);
        char parent[4096]; strcpy(parent,argv[1]);
        char *slash=strrchr(parent,'/'); CHECK(slash && slash!=parent); *slash=0;
        CHECK(snprintf(renamed,sizeof(renamed),"%s-retained",parent)<(int)sizeof(renamed));
        CHECK(rename(parent,renamed)==0 && mkdir(parent,0700)==0 && mkdir(argv[1],0700)==0);
        int decoy=open(argv[1],O_RDONLY|O_DIRECTORY); CHECK(decoy>=0);
        int data=openat(decoy,"decoy",O_WRONLY|O_CREAT|O_EXCL,0600); CHECK(data>=0 && write(data,"decoy",5)==5 && close(data)==0); close(decoy);
        int directory=open(alias,O_RDONLY|O_DIRECTORY); CHECK(directory>=0);
        data=openat(directory,"original",O_RDONLY|O_NOFOLLOW); CHECK(data>=0);
        char bytes[8]; CHECK(read(data,bytes,sizeof(bytes))==8 && !memcmp(bytes,"original",8) && close(data)==0);
        errno=0; CHECK(faccessat(directory,"decoy",F_OK,0)==-1 && errno==ENOENT);
        data=openat(directory,"caller-created",O_WRONLY|O_CREAT|O_EXCL,0600);
        CHECK(data>=0 && write(data,"caller",6)==6 && fsync(data)==0 && close(data)==0 && fsync(directory)==0);
        close(directory); _exit(0);
    }
    wait0(child);
    CHECK(stat(alias,&observed)==0 && observed.st_dev==accepted.st_dev && observed.st_ino==accepted.st_ino);
    child=fork(); CHECK(child>=0);
    if(!child) {
        close(source); close(root); drop(65534);
        errno=0; int denied=open(alias,O_RDONLY|O_DIRECTORY);
        CHECK(denied==-1 && errno==EACCES); _exit(0);
    }
    wait0(child);
    int acknowledgement[2],release[2]; CHECK(pipe(acknowledgement)==0 && pipe(release)==0);
    child=fork(); CHECK(child>=0);
    if(!child) {
        close(source); close(root); close(acknowledgement[0]); close(release[1]); drop(1300);
        CHECK(chdir(alias)==0 && write(acknowledgement[1],"R",1)==1);
        char c; CHECK(read(release[0],&c,1)==1 && c=='G' && chdir("/")==0); _exit(0);
    }
    close(acknowledgement[1]);close(release[0]);
    char c; CHECK(read(acknowledgement[0],&c,1)==1 && c=='R'); close(acknowledgement[0]);
    errno=0; CHECK(unmount(alias,0)==-1 && errno==EBUSY);
    struct statfs retained; CHECK(statfs(alias,&retained)==0 && !memcmp(&mounted.f_fsid,&retained.f_fsid,sizeof(fsid_t)));
    CHECK(write(release[1],"G",1)==1);close(release[1]);wait0(child);
    CHECK(unmount(alias,0)==0);
    close(source);close(root);
    CHECK(rmdir(alias)==0 && rmdir(state)==0);
    printf("{\"status\":\"passed-native-held-source-namespace\",\"caller_uid\":1300,\"foreign_uid\":65534,"
           "\"source_rename_refused_errno\":22,\"ancestor_rename_replacement_retained\":true,\"caller_io\":true,\"foreign_refused\":true,"
           "\"busy_refused_fsid_retained\":true,\"normal_unmount\":true,\"root_state_removed\":true}\n");
}
