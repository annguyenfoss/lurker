/* Dummy-key allocator controls. Elevate only an administrator-controlled copy. */
#include "locked-arena.h"
#include <sys/mman.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <errno.h>
#include <grp.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define CHECK(condition) do { if (!(condition)) { fprintf(stderr, "check failed at line %d (errno %d)\n", __LINE__, errno); exit(1); } } while (0)
static void drop(void)
{
    uid_t r, e, s;
    gid_t gr, ge, gs, gid = 1300;
    CHECK(setgroups(1, &gid) == 0 && setresgid(gid, gid, gid) == 0 && setresuid(1300,1300,1300) == 0);
    CHECK(getresuid(&r,&e,&s) == 0 && r == 1300 && e == 1300 && s == 1300);
    CHECK(getresgid(&gr,&ge,&gs) == 0 && gr == 1300 && ge == 1300 && gs == 1300);
    errno = 0; CHECK(setuid(0) == -1 && errno == EPERM);
    CHECK(df_key_arena_caller(1300,1300) == 0);
}

static int zero(const unsigned char *p, size_t length)
{
    for (size_t i = 0; i < length; i++) if (p[i]) return 0;
    return 1;
}

static void *concurrent(void *arg)
{
    (void)arg;
    for (int i = 0; i < 100; i++) {
        unsigned char *p = (unsigned char *)df_key_arena_allocate(64);
        CHECK(p && zero(p, DF_KEY_SLOT_BYTES));
        memset(p, 0xa5, 64);
        for (int j = 0; j < 64; j++) CHECK(p[j] == 0xa5);
        CHECK(df_key_arena_release(p,64) == 0);
    }
    return NULL;
}

int main(int argc, char **argv)
{
    struct rlimit core = {0,0};
    CHECK(setrlimit(RLIMIT_CORE,&core) == 0);
    if (argc == 2 && !strcmp(argv[1],"--unprivileged")) {
        CHECK(getuid() == 1300 && geteuid() == 1300);
        void *p = mmap(NULL,4096,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);
        CHECK(p != MAP_FAILED);
        errno=0; int status=mlock(p,4096), error=errno;
        CHECK(status == -1 && error == EPERM && munmap(p,4096) == 0);
        printf("{\"uid\":%u,\"euid\":%u,\"mlock_exit\":%d,\"errno\":%d}\n",getuid(),geteuid(),status,error);
        return 0;
    }
    CHECK(argc == 1 && getuid() == 0 && geteuid() == 0);
    CHECK(getenv("SUDO_UID") && !strcmp(getenv("SUDO_UID"),"1300"));
    CHECK(getenv("SUDO_GID") && !strcmp(getenv("SUDO_GID"),"1300"));
    /* This fork precedes any key arena. Its child proves that a later fork is
     * refused before creating another secret-bearing process. */
    pid_t child=fork(); CHECK(child>=0);
    if (!child) {
        CHECK(df_key_arena_init() == 0);
        drop();
        unsigned char *p=(unsigned char *)df_key_arena_allocate(32); CHECK(p);
        memset(p,0x5a,32);
        (void)fork();
        _exit(99);
    }
    int status; CHECK(waitpid(child,&status,0) == child && WIFEXITED(status) && WEXITSTATUS(status) == 78);
    CHECK(df_key_arena_init() == 0);
    errno=0; CHECK(df_key_arena_allocate(32) == NULL && errno == EPERM);
    drop();
    unsigned char *p=(unsigned char *)df_key_arena_allocate(32); CHECK(p && zero(p,DF_KEY_SLOT_BYTES));
    memset(p,0xa5,32);
    errno=0; CHECK(df_key_arena_close() == -1 && errno == EBUSY);
    errno=0; CHECK(df_key_arena_release(p,31) == -1 && errno == EINVAL);
    CHECK(df_key_arena_release(p,32) == 0 && zero(p,DF_KEY_SLOT_BYTES));
    errno=0; CHECK(df_key_arena_release(p,32) == -1 && errno == EINVAL);
    errno=0; CHECK(df_key_arena_allocate(DF_KEY_SLOT_BYTES+1) == NULL && errno == EINVAL);
    void *all[DF_KEY_SLOTS];
    for (int i=0;i<DF_KEY_SLOTS;i++) { all[i]=df_key_arena_allocate(64);CHECK(all[i]);memset(all[i],0x5a,64); }
    errno=0; CHECK(df_key_arena_allocate(64) == NULL && errno == ENOMEM);
    for (int i=0;i<DF_KEY_SLOTS;i++) CHECK(df_key_arena_release(all[i],64) == 0);
    pthread_t threads[8];
    for (int i=0;i<8;i++) CHECK(pthread_create(threads+i,NULL,concurrent,NULL) == 0);
    for (int i=0;i<8;i++) CHECK(pthread_join(threads[i],NULL) == 0);
    for (int i=0;i<DF_KEY_SLOTS;i++) { all[i]=df_key_arena_allocate(64);CHECK(all[i]&&zero((unsigned char *)all[i],DF_KEY_SLOT_BYTES)); }
    for (int i=0;i<DF_KEY_SLOTS;i++) CHECK(df_key_arena_release(all[i],64) == 0);
    CHECK(df_key_arena_close() == 0);
    char residency;
    errno=0; CHECK(mincore(p,4096,&residency) == -1 && errno == ENOMEM);
    errno=0; CHECK(df_key_arena_allocate(32) == NULL && errno == EPERM);
    printf("{\"uid\":%u,\"euid\":%u,\"gid\":%u,\"egid\":%u,\"fork_refusal_exit\":78,"
           "\"locked_bootstrap\":true,\"root_allocation_refused\":true,\"wipe_before_reuse\":true,"
           "\"live_close_refused\":true,\"hard_exhaustion\":true,\"concurrent_cycles\":800,\"unmapped_after_wipe\":true}\n",
           getuid(),geteuid(),getgid(),getegid());
    return 0;
}
