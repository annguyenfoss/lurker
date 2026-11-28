/* Native userspace candidate; no crypto changes or unlocked allocation fallback.
 * Compile as C or C++ and link exactly one instance into the CryFS executable.
 */
#ifndef __DragonFly__
#error genuine DragonFly required
#endif
#include "locked-arena.h"
#include <sys/mman.h>
#include <errno.h>
#include <pthread.h>
#include <stdint.h>
#include <string.h>
#include <unistd.h>

static pthread_mutex_t mutex = PTHREAD_MUTEX_INITIALIZER;
static unsigned char *mapping, *arena;
static const size_t arena_bytes = DF_KEY_SLOT_BYTES * DF_KEY_SLOTS;
static size_t used[DF_KEY_SLOTS];
static pid_t process;
static uid_t caller_uid;
static gid_t caller_gid;
static int ready, registered;

static void no_fork(void)
{
    /* No secret-bearing child is created, even if a future dependency tries
     * to fork. The caller records this as an unclean engine exit, never close0. */
    if (mapping) _exit(78);
}

static int caller(void)
{
    if (!mapping || !ready || getpid() != process || getuid() != caller_uid ||
        geteuid() != caller_uid || getgid() != caller_gid || getegid() != caller_gid) {
        errno = EPERM;
        return 0;
    }
    return 1;
}

int df_key_arena_init(void)
{
    if (getuid() || geteuid() || sysconf(_SC_PAGESIZE) != DF_KEY_SLOT_BYTES) { errno = EPERM; return -1; }
    int error = pthread_mutex_lock(&mutex);
    if (error) { errno = error; return -1; }
    if (mapping) { pthread_mutex_unlock(&mutex); errno = EALREADY; return -1; }
    size_t total = arena_bytes + 2 * DF_KEY_SLOT_BYTES;
    unsigned char *new_mapping = (unsigned char *)mmap(NULL, total, PROT_NONE,
                                                     MAP_PRIVATE | MAP_ANON, -1, 0);
    if (new_mapping == MAP_FAILED) { pthread_mutex_unlock(&mutex); return -1; }
    unsigned char *new_arena = new_mapping + DF_KEY_SLOT_BYTES;
    if (mprotect(new_arena, arena_bytes, PROT_READ | PROT_WRITE) ||
        madvise(new_arena, arena_bytes, MADV_NOCORE) ||
        minherit(new_mapping, total, INHERIT_NONE) || mlock(new_arena, arena_bytes)) {
        error = errno;
        munmap(new_mapping, total);
        pthread_mutex_unlock(&mutex); errno = error; return -1;
    }
    if (!registered) {
        error = pthread_atfork(no_fork, NULL, NULL);
        if (error) {
            munmap(new_mapping, total);
            pthread_mutex_unlock(&mutex); errno = error; return -1;
        }
        registered = 1;
    }
    /* Touch and zero every page before dropping privilege. No key allocation
     * is allowed until every real/effective/saved caller identity is verified. */
    explicit_bzero(new_arena, arena_bytes);
    explicit_bzero(used, sizeof(used));
    mapping = new_mapping; arena = new_arena; process = getpid(); ready = 0;
    pthread_mutex_unlock(&mutex);
    return 0;
}

int df_key_arena_caller(uid_t uid, gid_t gid)
{
    uid_t ruid, euid, suid;
    gid_t rgid, egid, sgid, groups[32];
    int count = getgroups(32, groups);
    if (!mapping || ready || getpid() != process || !uid || !gid || count < 0 ||
        getresuid(&ruid, &euid, &suid) || getresgid(&rgid, &egid, &sgid) ||
        ruid != uid || euid != uid || suid != uid || rgid != gid || egid != gid || sgid != gid) {
        errno = EPERM; return -1;
    }
    for (int i = 0; i < count; i++) if (groups[i] != gid) { errno = EPERM; return -1; }
    caller_uid = uid; caller_gid = gid; ready = 1;
    return 0;
}

void *df_key_arena_allocate(size_t bytes)
{
    if (!caller()) return NULL;
    if (!bytes || bytes > DF_KEY_SLOT_BYTES) { errno = EINVAL; return NULL; }
    int error = pthread_mutex_lock(&mutex);
    if (error) { errno = error; return NULL; }
    for (size_t i = 0; i < DF_KEY_SLOTS; i++) {
        if (!used[i]) {
            used[i] = bytes;
            pthread_mutex_unlock(&mutex);
            return arena + i * DF_KEY_SLOT_BYTES;
        }
    }
    pthread_mutex_unlock(&mutex); errno = ENOMEM; return NULL;
}

int df_key_arena_release(void *data, size_t bytes)
{
    if (!caller()) return -1;
    uintptr_t address = (uintptr_t)data, start = (uintptr_t)arena;
    if (address < start || address >= start + arena_bytes ||
        (address - start) % DF_KEY_SLOT_BYTES || !bytes) { errno = EINVAL; return -1; }
    size_t slot = (address - start) / DF_KEY_SLOT_BYTES;
    int error = pthread_mutex_lock(&mutex);
    if (error) { errno = error; return -1; }
    if (used[slot] != bytes) { pthread_mutex_unlock(&mutex); errno = EINVAL; return -1; }
    explicit_bzero(data, DF_KEY_SLOT_BYTES); /* Wipe while the mapping is locked. */
    used[slot] = 0;
    pthread_mutex_unlock(&mutex);
    return 0;
}

int df_key_arena_close(void)
{
    if (!caller()) return -1;
    int error = pthread_mutex_lock(&mutex);
    if (error) { errno = error; return -1; }
    for (size_t i = 0; i < DF_KEY_SLOTS; i++) {
        if (used[i]) { pthread_mutex_unlock(&mutex); errno = EBUSY; return -1; }
    }
    explicit_bzero(arena, arena_bytes);
    /* Native munlock needs root too. Unmapping after the locked wipe releases
     * the wired pages without regaining privilege or exposing an unlocked key. */
    if (munmap(mapping, arena_bytes + 2 * DF_KEY_SLOT_BYTES)) {
        error = errno; pthread_mutex_unlock(&mutex); errno = error; return -1;
    }
    mapping = arena = NULL; ready = 0; caller_uid = caller_gid = 0;
    pthread_mutex_unlock(&mutex);
    return 0;
}
