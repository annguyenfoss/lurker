/* Native DragonFly userspace mount broker candidate. No kernel modifications.
 * A protected mount target is intentional: arbitrary caller-controlled target
 * ancestry and product admission remain separate integration gates.
 */
#ifndef __DragonFly__
#error native DragonFly required
#endif
#include <sys/types.h>
#include <sys/stat.h>
#include <sys/mount.h>
#if defined(BROKER_CRYFS) && defined(BROKER_CRYPTOMATOR)
#error select exactly one managed engine
#endif
#if defined(BROKER_CRYFS) || defined(BROKER_CRYPTOMATOR)
#define BROKER_MANAGED
#include <vfs/nullfs/null.h>
#endif
#ifdef BROKER_CRYFS
#ifndef CRYFS_TRUSTED_ENGINE
#error CryFS privileged bootstrap requires one exact administrator-installed engine path
#endif
#endif
#ifdef BROKER_CRYPTOMATOR
#ifndef CRYPTOMATOR_TRUSTED_ENGINE
#error Cryptomator caller launcher requires one exact administrator-installed path
#endif
#endif
#include <sys/sysctl.h>
#include <sys/user.h>
#include <sys/file.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <sys/socket.h>
#include <sys/un.h>
#include <vfs/fuse/fuse_mount.h>
#include <errno.h>
#include <fcntl.h>
#include <grp.h>
#include <poll.h>
#include <pwd.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#include <dirent.h>

#ifdef BROKER_PRODUCT_TARGET
#define BROKER_PARENT_CLOSE_CONTROL
#endif

static pid_t worker;
static int reaped, worker_status, statefd, reply_fd = -1, unmounted;
static struct stat source_identity;
static fsid_t mounted_fsid;
static char target[80], label[80];
#ifdef BROKER_UNDERLAY_CLOSE_CONTROL
static int underlay_target = -1;
#endif
#ifdef BROKER_PARENT_CLOSE_CONTROL
#if defined(BROKER_MANAGED) && !defined(BROKER_PRODUCT_TARGET)
#error parent-target control currently qualifies the adopted-FD Go engine only
#endif
static int held_parent = -1;
static char target_name[256] = "m";
#endif
#ifdef BROKER_MANAGED
static char aliases[2][80];
static fsid_t alias_fsids[2];
static int alias_active[2];
static int authority_fd = -1, engine_ready_fd = -1, commit_sent;
#endif

static void event(const char *name, int error)
{
    char record[256];
    int size = snprintf(record, sizeof(record), "{\"event\":\"%s\",\"errno\":%d,\"pid\":%d,\"broker_pid\":%d}\n",
                        name, error, (int)worker, (int)getpid());
    (void)write(1, record, size);
    if (reply_fd >= 0) {
        size_t sent = 0;
        while (sent < (size_t)size) {
            ssize_t n = write(reply_fd, record + sent, size - sent);
            if (n < 0 && errno == EINTR) continue;
            if (n <= 0) break;
            sent += n;
        }
    }
}

static void die(const char *what)
{
    event(what, errno);
    exit(1);
}

/* No symlink component, and no writable administrator executable ancestor. */
static int anchored(const char *path, int executable)
{
    char copy[4096], *part, *save;
    struct stat st;
    int parent, next;
    if (path[0] != '/' || strlen(path) >= sizeof(copy)) { errno = EINVAL; return -1; }
    strcpy(copy, path + 1);
    parent = open("/", O_RDONLY | O_DIRECTORY | O_CLOEXEC);
    if (parent < 0) return -1;
    part = strtok_r(copy, "/", &save);
    while (part) {
        char *following = strtok_r(NULL, "/", &save);
        if (!strcmp(part, ".") || !strcmp(part, "..")) { errno = EINVAL; goto fail; }
        if (executable && (fstat(parent, &st) || st.st_uid || (st.st_mode & 0022))) goto fail;
        next = openat(parent, part, O_RDONLY | O_NOFOLLOW | O_CLOEXEC |
                      (following || !executable ? O_DIRECTORY : 0));
        if (next < 0) goto fail;
        close(parent); parent = next; part = following;
    }
    if (fstat(parent, &st)) goto fail;
    if (executable && (!S_ISREG(st.st_mode) || st.st_uid || (st.st_mode & 0022) ||
                       !(st.st_mode & 0111) || st.st_nlink != 1)) { errno = EPERM; goto fail; }
    return parent;
fail:
    close(parent);
    return -1;
}

static unsigned caller_number(const char *name)
{
    const char *value = getenv(name);
    char *end;
    unsigned long n;
    if (!value || !*value || strspn(value, "0123456789") != strlen(value)) {
        errno = EPERM; die("caller_missing");
    }
    errno = 0; n = strtoul(value, &end, 10);
    if (errno || *end || n == 0 || n > 2147483647UL) { errno = EPERM; die("caller_invalid"); }
    return (unsigned)n;
}

#ifdef BROKER_PRODUCT_TARGET
/* The broker's privileged open must not bypass the caller's ancestor access.
 * A short metadata-only child drops all credentials and reopens the pathname.
 * No privileged descriptors or credential pipes survive into that probe.
 */
static void caller_access(const char *path, int held, uid_t uid, gid_t gid, const char *what)
{
    struct stat expected;
    if (fstat(held, &expected)) die(what);
    pid_t probe = fork();
    if (probe < 0) die(what);
    if (!probe) {
        close(0); close(1); close(2); closefrom(3);
        if (setgroups(1, &gid) || setresgid(gid, gid, gid) || setresuid(uid, uid, uid) ||
            !issetugid() || getuid() != uid || geteuid() != uid ||
            setuid(0) == 0 || errno != EPERM) _exit(1);
        // Keep the native credential-change protection: no exec/reset of the
        // sugid state between dropping root and the actual access observation.
        int reopened = open(path, O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC);
        struct stat actual;
        if (reopened < 0 || fstat(reopened, &actual) || actual.st_dev != expected.st_dev ||
            actual.st_ino != expected.st_ino) _exit(1);
        _exit(0);
    }
    int status; pid_t observed;
    do { observed = waitpid(probe, &status, 0); } while (observed < 0 && errno == EINTR);
    if (observed != probe || !WIFEXITED(status) || WEXITSTATUS(status)) {
        errno = EACCES; die(what);
    }
}

/* Accept an existing private caller directory without changing its metadata.
 * Both its original parent and underlay are held before native publication.
 */
static int caller_target(const char *path, uid_t uid, gid_t gid)
{
    char parent[4096];
    if (path[0] != '/' || strlen(path) >= sizeof(parent)) { errno = EINVAL; die("target_path"); }
    strcpy(parent, path);
    char *name = strrchr(parent, '/') + 1;
    if (!*name || !strcmp(name, ".") || !strcmp(name, "..") || strlen(name) >= sizeof(target_name)) {
        errno = EINVAL; die("target_name");
    }
    strcpy(target_name, name);
    if (name == parent + 1) parent[1] = 0;
    else name[-1] = 0;
    held_parent = anchored(parent, 0);
    if (held_parent < 0) die("target_parent_hold");
    int fd = openat(held_parent, target_name, O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC);
    struct stat metadata;
    struct statfs parent_fs, target_fs;
    if (fd < 0 || fstat(fd, &metadata) || metadata.st_uid != uid || (metadata.st_mode & 0077) ||
        (metadata.st_dev == source_identity.st_dev && metadata.st_ino == source_identity.st_ino) ||
        fstatfs(held_parent, &parent_fs) || fstatfs(fd, &target_fs) ||
        memcmp(&parent_fs.f_fsid, &target_fs.f_fsid, sizeof(fsid_t))) {
        errno = EPERM; die("target_owner_or_underlay");
    }
    int copy = dup(fd);
    DIR *directory = copy < 0 ? NULL : fdopendir(copy);
    if (!directory) die("target_empty_open");
    struct dirent *entry;
    errno = 0;
    while ((entry = readdir(directory))) {
        if (strcmp(entry->d_name, ".") && strcmp(entry->d_name, "..")) {
            errno = ENOTEMPTY; die("target_not_empty");
        }
    }
    if (errno || closedir(directory)) die("target_empty_read");
    caller_access(path, fd, uid, gid, "caller_target_access");
    return fd;
}
#endif

static void birth(void)
{
    int mib[4] = {CTL_KERN, KERN_PROC, KERN_PROC_PID, worker};
    struct kinfo_proc kp;
    size_t length = sizeof(kp);
    memset(&kp, 0, sizeof(kp));
    int status = sysctl(mib, 4, &kp, &length, NULL, 0);
    if ((status && (errno == ENOENT || errno == ESRCH)) || (!status && !length)) {
        // KERN_PROC_PID omits zombies on this native kernel. Keep the same
        // bounded public ALL fallback as the separately qualified metadata tool.
        mib[2] = KERN_PROC_ALL;
        size_t bytes = 0;
        if (sysctl(mib, 3, NULL, &bytes, NULL, 0) || bytes > 16 * 1024 * 1024) die("worker_inventory_unknown");
        bytes += 64 * sizeof(kp);
        struct kinfo_proc *all = calloc(1, bytes);
        if (!all || sysctl(mib, 3, all, &bytes, NULL, 0) || bytes % sizeof(kp)) die("worker_inventory_unknown");
        int found = 0;
        for (size_t i = 0; i < bytes / sizeof(kp); i++) if (all[i].kp_pid == worker) { kp = all[i]; found++; }
        free(all);
        if (found != 1) die("worker_birth_unknown");
        length = sizeof(kp); status = 0;
    }
    if (status || length != sizeof(kp) || kp.kp_pid != worker || kp.kp_ppid != getpid() ||
        kp.kp_start.tv_sec <= 0) die("worker_birth_unknown");
    printf("{\"event\":\"worker\",\"pid\":%d,\"birth_sec\":%lld,\"birth_usec\":%ld,"
           "\"source_dev\":%llu,\"source_ino\":%llu}\n", (int)worker,
           (long long)kp.kp_start.tv_sec, kp.kp_start.tv_usec,
           (unsigned long long)source_identity.st_dev, (unsigned long long)source_identity.st_ino);
    fflush(stdout);
}

static int child_done(void)
{
    pid_t observed;
    if (reaped) return 1;
    do { observed = waitpid(worker, &worker_status, WNOHANG); } while (observed < 0 && errno == EINTR);
    if (observed < 0) die("worker_wait_unknown");
    if (observed == 0) return 0;
    reaped = 1;
    int fd = openat(statefd, "worker-exit.json", O_WRONLY | O_CREAT | O_EXCL | O_NOFOLLOW, 0600);
    if (fd < 0) die("worker_result_open");
    char record[128];
    int n = snprintf(record, sizeof(record), "{\"pid\":%d,\"wait_status\":%d}\n", (int)worker, worker_status);
    if (write(fd, record, n) != n || fsync(fd) || close(fd) || fsync(statefd)) die("worker_result_sync");
    return 1;
}

/* Absence from NOWAIT is never accepted as completed unmount authority. */
static int mount_identity(int capture)
{
#ifdef BROKER_PARENT_CLOSE_CONTROL
    struct statfs held;
    if (fchdir(held_parent)) return 0;
    int observed = statfs(target_name, &held);
    int error = errno;
    if (fchdir(statefd)) die("identity_cwd_restore");
    errno = error;
    if (observed) return 0;
#endif
    int count = getfsstat(NULL, 0, MNT_NOWAIT), found = 0;
    if (count < 0 || count > 65536) return 0;
    size_t size = (size_t)(count + 16) * sizeof(struct statfs);
    struct statfs *rows = calloc(1, size);
    if (!rows) return 0;
    count = getfsstat(rows, size, MNT_NOWAIT);
    if (count < 0 || (size_t)count > size / sizeof(*rows)) { free(rows); return 0; }
    for (int i = 0; i < count; i++) {
        struct statfs *s = rows + i;
#ifdef BROKER_PARENT_CLOSE_CONTROL
        // Native cached mount names follow ancestor renames. Bind the cached
        // entry to the original held parent's actual mount, rather than a name.
        if (memcmp(&s->f_fsid, &held.f_fsid, sizeof(fsid_t))) continue;
#else
        if (strncmp(s->f_mntonname, target, sizeof(s->f_mntonname))) continue;
#endif
        if (strncmp(s->f_mntfromname, label, sizeof(s->f_mntfromname)) ||
            strncmp(s->f_fstypename, "fuse", sizeof(s->f_fstypename)) ||
            (s->f_flags & MNT_RDONLY)) continue;
        if (capture) mounted_fsid = s->f_fsid;
        if (memcmp(&mounted_fsid, &s->f_fsid, sizeof(fsid_t)) == 0) found++;
    }
    free(rows);
    return found == 1;
}

static int ready_for(int fd, const char *expected, int seconds)
{
    char bytes[6];
    size_t used = 0;
    struct timespec start, now;
    if (clock_gettime(CLOCK_MONOTONIC, &start)) die("ready_clock");
    while (used < sizeof(bytes)) {
        if (clock_gettime(CLOCK_MONOTONIC, &now)) die("ready_clock");
        if (now.tv_sec - start.tv_sec >= seconds) break;
        struct pollfd wait = {fd, POLLIN | POLLHUP, 0};
        int n = poll(&wait, 1, 100);
        if (n < 0 && errno == EINTR) continue;
        if (n < 0 || child_done()) return 0;
        if (n > 0) {
            ssize_t got = read(fd, bytes + used, sizeof(bytes) - used);
            if (got < 0 && errno == EINTR) continue;
            if (got <= 0) return 0;
            used += got;
        }
    }
    return used == sizeof(bytes) && !memcmp(bytes, expected, sizeof(bytes));
}

static int ready(int fd, const char *expected) { return ready_for(fd, expected, 45); }

#ifdef BROKER_MANAGED
/* Managed engines use absolute inputs. Native null mounts anchor both
 * accepted directories beneath administrator-controlled session ancestors.
 * Root performs metadata/native mount operations only; worker data I/O is caller.
 */
static void source_alias(int index, int source, const char *state, const char *name)
{
    if (snprintf(aliases[index], sizeof(aliases[index]), "%s/%s", state, name) >= (int)sizeof(aliases[index]) ||
        mkdirat(statefd, name, 0000)) die("source_alias_target");
    int root = open("/", O_RDONLY | O_DIRECTORY | O_CLOEXEC);
    if (root < 0 || fchdir(source)) die("source_alias_hold");
    struct null_args args = {.target = "."};
    int status = mount("null", aliases[index], MNT_NOSUID | MNT_NODEV | MNT_NOEXEC, &args);
    int error = errno;
    if (fchdir(root) || close(root)) die("source_alias_restore");
    if (status) { errno = error; die("source_alias_mount"); }
    alias_active[index] = 1;
    struct stat original, alias;
    struct statfs fs;
    if (fstat(source, &original) || stat(aliases[index], &alias) || statfs(aliases[index], &fs) ||
        original.st_dev != alias.st_dev || original.st_ino != alias.st_ino ||
        strcmp(fs.f_fstypename, "null")) die("source_alias_identity");
    alias_fsids[index] = fs.f_fsid;
    printf("{\"event\":\"source_alias\",\"index\":%d,\"fsid0\":%d,\"fsid1\":%d}\n",
           index, fs.f_fsid.val[0], fs.f_fsid.val[1]); fflush(stdout);
}

static int close_aliases(void)
{
    for (int i = 1; i >= 0; i--) if (alias_active[i]) {
        struct statfs fs;
        if (statfs(aliases[i], &fs) || strcmp(fs.f_fstypename, "null") ||
            memcmp(&fs.f_fsid, &alias_fsids[i], sizeof(fsid_t))) {
            event("source_alias_identity_unknown_retained", ESTALE); return 0;
        }
        if (unmount(aliases[i], 0)) { event("source_alias_busy_retained", errno); return 0; }
        alias_active[i] = 0;
    }
    return 1;
}

static int authority_message(const char *message)
{
    struct pollfd writable = {authority_fd, POLLOUT, 0};
    int status;
    do { status = poll(&writable, 1, 1000); } while (status < 0 && errno == EINTR);
    if (status != 1 || !(writable.revents & POLLOUT)) return 0;
    ssize_t sent;
    do { sent = write(authority_fd, message, 6); } while (sent < 0 && errno == EINTR);
    return sent == 6;
}
#endif

#if defined(BROKER_HELD_CLOSE_CONTROL) || defined(BROKER_UNDERLAY_CLOSE_CONTROL) || defined(BROKER_PARENT_CLOSE_CONTROL)
/* Ordinary native API control, not a product fallback for unsafe ancestry.
 * The child alone pins the mounted root as cwd. The parent closes its duplicate
 * before allowing the syscall, so any EBUSY is not caused by a parent-held FD.
 */
static int held_close_control(void)
{
    struct statfs identity;
#ifdef BROKER_PARENT_CLOSE_CONTROL
    int fd = dup(held_parent);
    if (fd < 0) die("parent_close_hold");
#elif defined(BROKER_UNDERLAY_CLOSE_CONTROL)
    /* Retain the directory opened before publication, rather than opening the
     * mounted root. This ordinary API control still uses protected targets. */
    int fd = dup(underlay_target);
    if (fd < 0 || fstatfs(fd, &identity) ||
        !memcmp(&identity.f_fsid, &mounted_fsid, sizeof(fsid_t))) die("underlay_close_identity");
#else
    int fd = open(target, O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC);
    if (fd < 0 || fstatfs(fd, &identity) ||
        memcmp(&identity.f_fsid, &mounted_fsid, sizeof(fsid_t))) die("held_close_identity");
#endif
    int go[2], result[2];
    if (pipe(go) || pipe(result)) die("held_close_pipe");
    pid_t pid = fork();
    if (pid < 0) die("held_close_fork");
    if (!pid) {
        close(go[1]); close(result[0]);
        char byte;
        int observed[2];
        if (read(go[0], &byte, 1) != 1 || fchdir(fd)) _exit(125);
        close(fd); close(go[0]);
        errno = 0;
#ifdef BROKER_PARENT_CLOSE_CONTROL
        if (statfs(target_name, &identity) || memcmp(&identity.f_fsid, &mounted_fsid, sizeof(fsid_t))) _exit(127);
        observed[0] = unmount(target_name, 0);
#else
        observed[0] = unmount(".", 0);
#endif
        observed[1] = errno;
        if (write(result[1], observed, sizeof(observed)) != sizeof(observed)) _exit(126);
        _exit(0);
    }
    close(fd); close(go[0]); close(result[1]);
    if (write(go[1], "G", 1) != 1) die("held_close_start");
    close(go[1]);
    int observed[2], status;
    if (read(result[0], observed, sizeof(observed)) != sizeof(observed) ||
        waitpid(pid, &status, 0) != pid || !WIFEXITED(status) || WEXITSTATUS(status)) die("held_close_result");
    close(result[0]);
    if (!observed[0]) { event("held_close_succeeded", 0); return 1; }
    event("held_close_refused", observed[1]);
    errno = observed[1];
    return 0;
}
#endif

static int request_close(void)
{
    if (!unmounted) {
        if (child_done()) { event("worker_exited_before_close_retained", worker_status); return 0; }
        if (!mount_identity(0)) { event("mount_identity_unknown_retained", ESTALE); return 0; }
#ifdef BROKER_MANAGED
        if (!authority_message("LDFB1\n") || !ready(engine_ready_fd, "LDFB1\n")) {
            event("engine_prepare_unconfirmed_retained", EPIPE); return 0;
        }
#endif
        event("unmount_enter", 0);
#ifdef BROKER_PARENT_CLOSE_CONTROL
        if (!held_close_control()) {
            int error = errno;
#ifdef BROKER_MANAGED
            if (!authority_message("LDFR1\n") || !ready(engine_ready_fd, "LDFR1\n")) {
                event("engine_cancel_unconfirmed_retained", error); return 0;
            }
#endif
            event("close_refused_retained", error); return 0;
        }
#else
#if defined(BROKER_HELD_CLOSE_CONTROL) || defined(BROKER_UNDERLAY_CLOSE_CONTROL)
        if (!held_close_control()) {
#endif
        if (unmount(target, 0)) {
            int error = errno;
#ifdef BROKER_MANAGED
            if (!authority_message("LDFR1\n") || !ready(engine_ready_fd, "LDFR1\n")) {
                event("engine_cancel_unconfirmed_retained", error); return 0;
            }
#endif
            event("close_refused_retained", error); return 0;
        }
#if defined(BROKER_HELD_CLOSE_CONTROL) || defined(BROKER_UNDERLAY_CLOSE_CONTROL)
        }
#endif
#endif
        unmounted = 1;
        // This is supporting evidence for a later authenticated retry, never
        // authority by itself: closed still requires this broker's own wait0.
        int proof = openat(statefd, "normal-unmount.json", O_WRONLY | O_CREAT | O_EXCL | O_NOFOLLOW, 0600);
        if (proof < 0) die("unmount_proof_open_retained");
        char record[512];
        int length = snprintf(record, sizeof(record),
            "{\"protocol\":1,\"pid\":%d,\"source_dev\":%llu,\"source_ino\":%llu,\"fsid\":[%d,%d],\"status\":0}\n",
            (int)worker, (unsigned long long)source_identity.st_dev, (unsigned long long)source_identity.st_ino,
            mounted_fsid.val[0], mounted_fsid.val[1]);
        if (write(proof, record, length) != length || fsync(proof) || close(proof) || fsync(statefd)) die("unmount_proof_sync_retained");
        event("normal_unmount_proved", 0);
    }
#ifdef BROKER_MANAGED
    if (!commit_sent) {
        if (!authority_message("LDFU1\n")) { event("engine_commit_unconfirmed_retained", EPIPE); return 0; }
        commit_sent = 1;
    }
#endif
    for (int i = 0; i < 450 && !child_done(); i++) {
        struct timespec delay = {0, 100000000}; nanosleep(&delay, NULL);
    }
    if (!reaped || !WIFEXITED(worker_status) || WEXITSTATUS(worker_status)) {
        event("worker_close_unconfirmed_retained", reaped ? worker_status : EBUSY);
        return 0;
    }
#ifdef BROKER_MANAGED
    if (!close_aliases()) return 0;
#endif
    return 1;
}

static int control_socket(const char *state, int server)
{
    struct sockaddr_un address;
    memset(&address, 0, sizeof(address));
    address.sun_family = AF_UNIX;
    if (snprintf(address.sun_path, sizeof(address.sun_path), "%s/control.sock", state) >=
        (int)sizeof(address.sun_path)) { errno = EINVAL; die("control_path"); }
    address.sun_len = sizeof(address);
    int fd = socket(AF_UNIX, SOCK_STREAM | SOCK_CLOEXEC, 0);
    if (fd < 0) die("control_socket");
    if (server) {
        if (bind(fd, (struct sockaddr *)&address, sizeof(address)) ||
            chmod(address.sun_path, 0600) || listen(fd, 4)) die("control_bind");
    } else {
        struct stat s;
        if (lstat(address.sun_path, &s) || !S_ISSOCK(s.st_mode) || s.st_uid ||
            (s.st_mode & 0777) != 0600) { errno = EPERM; die("control_owner"); }
        if (connect(fd, (struct sockaddr *)&address, sizeof(address))) die("control_connect");
    }
    return fd;
}

static int reconnect_close(const char *state)
{
    if (strncmp(state, "/var/run/ldf-", 13) || strlen(state) > 60 ||
        strspn(state + 13, "abcdefghijklmnopqrstuvwxyz0123456789-") != strlen(state + 13)) {
        errno = EINVAL; die("control_state");
    }
    int held = anchored(state, 0);
    struct stat s;
    if (held < 0 || fstat(held, &s) || s.st_uid || (s.st_mode & 0022)) die("control_state_owner");
    int fd = control_socket(state, 0);
    uid_t peer; gid_t group;
    if (getpeereid(fd, &peer, &group) || peer) { errno = EPERM; die("control_peer"); }
    struct timeval limit = {60, 0};
    if (setsockopt(fd, SOL_SOCKET, SO_RCVTIMEO, &limit, sizeof(limit))) die("control_timeout");
    char request[64], response[65536];
    int n = snprintf(request, sizeof(request), "%u CLOSE\n", caller_number("SUDO_UID"));
    if (write(fd, request, n) != n) die("control_send");
    size_t used = 0;
    while (used < sizeof(response) - 1) {
        ssize_t got = read(fd, response + used, sizeof(response) - 1 - used);
        if (got < 0 && errno == EINTR) continue;
        if (got < 0) die("control_receive");
        if (!got) break;
        used += got;
    }
    response[used] = 0;
    (void)write(1, response, used);
    close(fd); close(held);
    return strstr(response, "\"event\":\"closed\"") ? 0 : 1;
}

int main(int argc, char **argv)
{
    /* SOURCE must belong to the actual authorized caller. STATE is new and
     * administrator controlled, so its mount target cannot be renamed/swapped.
     * The Go engine is executed after irreversible caller drop. The CryFS
     * variant executes a verified empty-page bootstrap which drops before its
     * original main can parse credentials/config or perform routine data I/O.
     */
    if (getuid() || geteuid()) { errno = EPERM; die("usage_or_privilege"); }
    if (signal(SIGPIPE, SIG_IGN) == SIG_ERR) die("signal_setup");
    if (argc == 3 && !strcmp(argv[1], "--close")) return reconnect_close(argv[2]);
#ifdef BROKER_MANAGED
    if (argc != 5
#ifdef BROKER_PRODUCT_TARGET
        + 1
#endif
    ) { errno = EINVAL; die("usage"); }
#ifdef BROKER_CRYFS
    if (strcmp(argv[3], CRYFS_TRUSTED_ENGINE)) { errno = EPERM; die("bootstrap_engine_refused"); }
#else
    if (strcmp(argv[3], CRYPTOMATOR_TRUSTED_ENGINE)) { errno = EPERM; die("caller_engine_refused"); }
#endif
#else
    if (argc != 4
#ifdef BROKER_PRODUCT_TARGET
        + 1
#endif
    ) { errno = EINVAL; die("usage"); }
#endif
    uid_t uid = caller_number("SUDO_UID");
    gid_t gid = caller_number("SUDO_GID");
    struct passwd *pw = getpwuid(uid);
    if (!pw || pw->pw_gid != gid) { errno = EPERM; die("caller_account_mismatch"); }
    char home[4096];
    if (strlen(pw->pw_dir) >= sizeof(home)) { errno = EINVAL; die("caller_home"); }
    strcpy(home, pw->pw_dir);
    if (strncmp(argv[2], "/var/run/ldf-", 13) || strlen(argv[2]) > 60 ||
        strspn(argv[2] + 13, "abcdefghijklmnopqrstuvwxyz0123456789-") != strlen(argv[2] + 13) ||
        !argv[2][13]) { errno = EINVAL; die("invalid_state_name"); }
    int enginefd = anchored(argv[3], 1);
    if (enginefd < 0) die("untrusted_engine");
    int source = anchored(argv[1], 0);
    if (source < 0 || fstat(source, &source_identity)) die("source_open");
    if (source_identity.st_uid != uid || (source_identity.st_mode & 0022)) { errno = EPERM; die("source_owner"); }
    if (flock(source, LOCK_EX | LOCK_NB)) die("source_locked");
#ifdef BROKER_PRODUCT_TARGET
    caller_access(argv[1], source, uid, gid, "caller_source_access");
    int external_target = caller_target(argv[argc - 1], uid, gid);
#endif
#ifdef BROKER_MANAGED
    int local_source = anchored(argv[4], 0);
    struct stat local_identity;
    if (local_source < 0 || fstat(local_source, &local_identity) || local_identity.st_uid != uid ||
        (local_identity.st_mode & 0077)) { errno = EPERM; die("local_state_owner"); }
#ifdef BROKER_PRODUCT_TARGET
    caller_access(argv[4], local_source, uid, gid, "caller_state_access");
#endif
#ifdef BROKER_CRYFS
    struct stat config_identity;
    int initialize = fstatat(source, "cryfs.config", &config_identity, AT_SYMLINK_NOFOLLOW);
    if (initialize && errno != ENOENT) die("config_metadata");
    const char *logical_source = argv[1];
    const char *initial_source = getenv("LURKER_CRYFS_INITIAL_SOURCE");
    if (initial_source) {
        /* A new privately staged vault will be published at this stable label.
         * It supplies history metadata only; the held source FD remains the
         * sole authority for all ciphertext I/O. Existing opens cannot override
         * their original identity label. */
        if (!initialize || initial_source[0] != '/' || strlen(initial_source) >= 4096) {
            errno = EINVAL; die("initial_source_label_refused");
        }
        logical_source = initial_source;
    }
#endif
#endif
    umask(077);
    if (mkdir(argv[2], 0711) || chmod(argv[2], 0711)) die("state_create");
    statefd = anchored(argv[2], 0);
    if (statefd < 0) die("state_open");
#ifndef BROKER_PRODUCT_TARGET
    int target_parent = statefd;
#endif
    const char *target_relative = "m";
#if defined(BROKER_PARENT_CLOSE_CONTROL) && !defined(BROKER_PRODUCT_TARGET)
    if (mkdirat(statefd, "p", 0711)) die("caller_parent_create");
    int pfd = openat(statefd, "p", O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC);
    if (pfd < 0 || mkdirat(pfd, "a", 0711)) die("caller_target_parent_create");
    held_parent = openat(pfd, "a", O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC);
    if (held_parent < 0) die("caller_target_parent_hold");
    target_parent = held_parent;
    target_relative = "p/a/m";
    if (mkdirat(target_parent, "m", 0700)) die("caller_target_create");
#else
    if (mkdirat(statefd, "m", 0000)) die("target_create");
#endif
#ifdef BROKER_MANAGED
    source_alias(0, source, argv[2], "b");
    source_alias(1, local_source, argv[2], "s");
#endif
#ifdef BROKER_PRODUCT_TARGET
    int held_target = external_target;
#else
    int held_target = openat(target_parent, "m", O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC);
#endif
    if (held_target < 0) die("target_hold");
#ifdef BROKER_UNDERLAY_CLOSE_CONTROL
    underlay_target = held_target;
#endif
#if defined(BROKER_PARENT_CLOSE_CONTROL) && !defined(BROKER_PRODUCT_TARGET)
    // Publish caller ownership only after all exact directories are held. The
    // held target is used as cwd for mounting, and its parent for normal close.
    if (fchmod(pfd, 0711) || fchmod(held_parent, 0711) ||
        fchown(held_target, uid, gid) || fchown(held_parent, uid, gid) || fchown(pfd, uid, gid)) die("caller_target_owner");
    close(pfd);
#endif
    if (snprintf(target, sizeof(target), "%s/%s", argv[2], target_relative) >= (int)sizeof(target) ||
        snprintf(label, sizeof(label), "%s/fuse", argv[2]) >= (int)sizeof(label)) die("path_length");
    if (symlinkat("/dev/fuse", statefd, "fuse")) die("label_create");
    int fuse = open("/dev/fuse", O_RDWR | O_CLOEXEC);
    if (fuse < 0) die("fuse_open");
    int input[2], acknowledgement[2];
    if (pipe(input) || pipe(acknowledgement)) die("pipe_create");
#ifdef BROKER_MANAGED
    int authority[2];
    if (pipe(authority)) die("authority_pipe");
    authority_fd = authority[1]; engine_ready_fd = acknowledgement[0];
    if (fcntl(authority_fd, F_SETFL, O_NONBLOCK)) die("authority_nonblocking");
#endif
    int log = openat(statefd, "engine.log", O_WRONLY | O_CREAT | O_EXCL | O_NOFOLLOW, 0600);
    if (log < 0) die("engine_log");
    /* Copy desired inherited descriptors above all fixed child descriptor slots. */
#ifdef BROKER_MANAGED
    int fds[6] = {fuse, source, acknowledgement[1], input[0], local_source, authority[0]};
#else
    int fds[4] = {fuse, source, acknowledgement[1], input[0]};
#endif
    for (size_t i = 0; i < sizeof(fds) / sizeof(*fds); i++)
        if ((fds[i] = fcntl(fds[i], F_DUPFD_CLOEXEC, 16)) < 0) die("fd_hold");
    struct rlimit core = {0, 0};
    if (setrlimit(RLIMIT_CORE, &core)) die("core_limit");
    int birth_gate[2];
    if (pipe(birth_gate)) die("birth_gate_create");
    worker = fork();
    if (worker < 0) die("fork");
    if (!worker) {
        close(birth_gate[1]);
        char release;
        ssize_t received;
        do { received = read(birth_gate[0], &release, 1); } while (received < 0 && errno == EINTR);
        if (received != 1 || release != 'G') _exit(124);
        close(birth_gate[0]);
        if (dup2(log, 1) < 0 || dup2(log, 2) < 0 || dup2(fds[3], 0) < 0 ||
            dup2(fds[0], 3) < 0 || dup2(fds[1], 4) < 0 || dup2(fds[2], 5) < 0) _exit(125);
        char home_env[sizeof(home) + 6];
        snprintf(home_env, sizeof(home_env), "HOME=%s", home);
#ifdef BROKER_MANAGED
        if (dup2(fds[4], 6) < 0) _exit(125);
        if (dup2(fds[5], 7) < 0) _exit(125);
        closefrom(8);
#ifdef BROKER_CRYFS
        char uid_env[64], gid_env[64], state_env[128], original_env[4140];
        snprintf(uid_env, sizeof(uid_env), "SUDO_UID=%u", uid);
        snprintf(gid_env, sizeof(gid_env), "SUDO_GID=%u", gid);
        snprintf(state_env, sizeof(state_env), "CRYFS_LOCAL_STATE_DIR=%s", aliases[1]);
        if (snprintf(original_env, sizeof(original_env), "LURKER_CRYFS_ORIGINAL_SOURCE=%s", logical_source) >= (int)sizeof(original_env)) _exit(125);
        char *env[] = {"PATH=/usr/bin:/bin", home_env, uid_env, gid_env, state_env,
                       original_env, "LURKER_CRYFS_MANAGED=1", "CRYFS_FRONTEND=noninteractive", "CRYFS_NO_UPDATE_CHECK=1", NULL};
        char *create_args[] = {argv[3], "-f", "--cipher", "aes-256-gcm", "--blocksize", "16384", aliases[0], target, NULL};
        char *open_args[] = {argv[3], "-f", aliases[0], target, NULL};
        // The identified engine locks only empty pages then permanently drops
        // every credential before its original main parses a vault/password.
        execve(argv[3], initialize ? create_args : open_args, env);
#else
        // The JVM and every crypto/data operation execute only after the same
        // irreversible real/effective/saved credential drop as the Go engine.
        if (setgroups(1, &gid) || setresgid(gid, gid, gid) || setresuid(uid, uid, uid) ||
            getuid() != uid || geteuid() != uid || getgid() != gid || getegid() != gid ||
            setuid(0) == 0 || errno != EPERM || chdir("/")) _exit(126);
        char *env[] = {"PATH=/usr/bin:/bin", home_env, "LURKER_DFLY_MANAGED=1", NULL};
        char *args[] = {argv[3], "mount", aliases[0], target, NULL};
        execve(argv[3], args, env);
#endif
#else
        closefrom(6);
        if (setgroups(1, &gid) || setresgid(gid, gid, gid) || setresuid(uid, uid, uid) ||
            getuid() != uid || geteuid() != uid || getgid() != gid || getegid() != gid ||
            setuid(0) == 0 || errno != EPERM || fchdir(4)) _exit(126);
        char *env[] = {"PATH=/usr/bin:/bin", home_env, "GOMAXPROCS=1",
                       "LURKER_GOC_HELD_SOURCE_FD=4", "LURKER_GOC_READY_FD=5", NULL};
        char *args[] = {argv[3], "-fg", "-noprealloc", ".", "/dev/fd/3", NULL};
        execve(argv[3], args, env);
#endif
        _exit(127);
    }
    close(birth_gate[0]);
    birth();
    if (write(birth_gate[1], "G", 1) != 1 || close(birth_gate[1])) die("birth_gate_release");
    for (size_t i = 0; i < sizeof(fds) / sizeof(*fds); i++) close(fds[i]);
    close(input[0]); close(acknowledgement[1]); close(log); close(enginefd);
#ifdef BROKER_MANAGED
    close(authority[0]);
#endif
    /* Unbuffered stdin: never prefetch a later control command into a secret. */
    char password[65538];
    size_t used = 0;
    while (used < sizeof(password)) {
        ssize_t n = read(0, password + used, 1);
        if (n < 0 && errno == EINTR) continue;
        if (n != 1) die("credential_read");
        if (password[used++] == '\n') break;
    }
    if (used > 65537 || password[used - 1] != '\n' || memchr(password, 0, used)) die("credential_size");
    size_t sent = 0;
    while (sent < used) {
        ssize_t n = write(input[1], password + sent, used - sent);
        if (n < 0 && errno == EINTR) continue;
        if (n <= 0) die("credential_write");
        sent += n;
    }
    explicit_bzero(password, sizeof(password)); close(input[1]);
    struct timespec authentication_start, authentication_end;
    if (clock_gettime(CLOCK_MONOTONIC, &authentication_start)) die("authentication_clock");
    // Password KDF plus durable first-vault creation is a different phase from
    // short lifecycle acknowledgments. Keep its own bounded startup budget.
#ifdef BROKER_CRYFS
    int authentication_confirmed = ready_for(acknowledgement[0], "LDFA1\n", 180);
#else
    int authentication_confirmed = ready(acknowledgement[0], "LDFA1\n");
#endif
    if (clock_gettime(CLOCK_MONOTONIC, &authentication_end)) die("authentication_clock");
    long long authentication_ms = (authentication_end.tv_sec - authentication_start.tv_sec) * 1000LL +
        (authentication_end.tv_nsec - authentication_start.tv_nsec) / 1000000;
    printf("{\"event\":\"authentication_timing\",\"confirmed\":%s,\"elapsed_ms\":%lld}\n",
           authentication_confirmed ? "true" : "false", authentication_ms); fflush(stdout);
    if (!authentication_confirmed) {
        event("authentication_unconfirmed_no_mount", 0);
        if (child_done()) {
#ifdef BROKER_MANAGED
            if (!close_aliases()) for (;;) pause();
#endif
            return 1;
        }
        for (;;) pause();
    }
    struct fuse_mount_info info;
    memset(&info, 0, sizeof(info));
    info.flags = FUSE_MOUNT_DEFAULT_PERMISSIONS | FUSE_MOUNT_ALLOW_OTHER;
    info.fd = fuse; info.from = label;
    int mount_result;
#ifdef BROKER_PARENT_CLOSE_CONTROL
    if (fchdir(held_target)) die("target_cwd");
    mount_result = mount("fuse", ".", MNT_NOSUID | MNT_NODEV | MNT_NOEXEC, &info);
    int mount_error = errno;
    if (fchdir(statefd)) die("target_cwd_restore");
    errno = mount_error;
#else
    mount_result = mount("fuse", target, MNT_NOSUID | MNT_NODEV | MNT_NOEXEC, &info);
#endif
    if (mount_result) {
        event("mount_failed_retained", errno);
        // Preserve the original wait status if the engine already failed; do
        // not lose it by exiting its supervisor during a startup transport fault.
        for (;;) {
            (void)child_done();
            struct timespec delay = {0, 100000000}; nanosleep(&delay, NULL);
        }
    }
    int confirmed = mount_identity(1) && ready(acknowledgement[0], "LDFG1\n") && mount_identity(0);
#ifndef BROKER_MANAGED
    close(acknowledgement[0]);
#endif
    if (confirmed) {
        printf("{\"event\":\"mounted\",\"fsid0\":%d,\"fsid1\":%d,\"pid\":%d}\n",
               mounted_fsid.val[0], mounted_fsid.val[1], (int)worker); fflush(stdout);
    } else event("startup_unconfirmed_retained", 0);
    int listener = control_socket(argv[2], 1);
    int stdin_open = 1, closed = 0;
    char command[16];
    while (!closed) {
        struct pollfd fds_poll[] = {{stdin_open ? 0 : -1, POLLIN | POLLHUP, 0},
                                    {listener, POLLIN, 0}
#ifdef BROKER_MANAGED
                                    ,{acknowledgement[0], POLLIN | POLLHUP, 0}
#endif
        };
        int n = poll(fds_poll, sizeof(fds_poll) / sizeof(*fds_poll), 500);
        if (n < 0 && errno == EINTR) continue;
        if (n < 0) die("control_poll");
        (void)child_done();
#ifdef BROKER_MANAGED
        if (fds_poll[2].revents) {
            char request[6]; ssize_t count = read(acknowledgement[0], request, sizeof(request));
            if (count == 6 && !memcmp(request, "LDFC1\n", 6)) closed = request_close();
            else { event("engine_control_closed_retained", count < 0 ? errno : EPIPE);
                   close(acknowledgement[0]); acknowledgement[0] = -1; }
        }
#endif
        if (stdin_open && fds_poll[0].revents) {
            if (!fgets(command, sizeof(command), stdin)) {
                stdin_open = 0;
                event("controller_lost_retained", 0);
            } else if (strcmp(command, "CLOSE\n")) event("invalid_command_retained", EINVAL);
            else closed = request_close();
        }
        if (!closed && (fds_poll[1].revents & POLLIN)) {
            int client = accept(listener, NULL, NULL);
            if (client < 0) { if (errno == EINTR) continue; die("control_accept"); }
            uid_t peer; gid_t group;
            struct timeval limit = {5, 0};
            setsockopt(client, SOL_SOCKET, SO_RCVTIMEO, &limit, sizeof(limit));
            setsockopt(client, SOL_SOCKET, SO_SNDTIMEO, &limit, sizeof(limit));
            char request[64], wanted[64];
            size_t used = 0;
            while (used < sizeof(request) - 1) {
                ssize_t got = read(client, request + used, 1);
                if (got < 0 && errno == EINTR) continue;
                if (got != 1) break;
                if (request[used++] == '\n') break;
            }
            request[used] = 0;
            snprintf(wanted, sizeof(wanted), "%u CLOSE\n", uid);
            reply_fd = client;
            if (getpeereid(client, &peer, &group) || peer || strcmp(request, wanted))
                event("control_caller_refused_retained", EPERM);
            else closed = request_close();
            if (!closed) { close(client); reply_fd = -1; }
        }
    }
    if (unlinkat(statefd, "fuse", 0) || unlinkat(statefd, "control.sock", 0) || fsync(statefd)) die("label_cleanup");
    /* Persist the broker's positive terminal decision after its own worker
     * wait0, successful normal unmount and managed-alias cleanup. A lost client
     * reply can use this receipt; process/mount absence alone is insufficient. */
    int terminal = openat(statefd, "closed.json", O_WRONLY | O_CREAT | O_EXCL | O_NOFOLLOW, 0600);
    if (terminal < 0) die("terminal_proof_open_retained");
    char record[512];
    int length = snprintf(record, sizeof(record),
        "{\"protocol\":1,\"pid\":%d,\"source_dev\":%llu,\"source_ino\":%llu,\"fsid\":[%d,%d],\"status\":0,\"worker_wait_status\":0,\"aliases_closed\":true}\n",
        (int)worker, (unsigned long long)source_identity.st_dev, (unsigned long long)source_identity.st_ino,
        mounted_fsid.val[0], mounted_fsid.val[1]);
    if (write(terminal, record, length) != length || fsync(terminal) || close(terminal) || fsync(statefd)) die("terminal_proof_sync_retained");
    close(fuse); close(held_target); close(source); close(statefd); close(listener);
#ifdef BROKER_PARENT_CLOSE_CONTROL
    close(held_parent);
#endif
#ifdef BROKER_MANAGED
    close(local_source); if (acknowledgement[0] >= 0) close(acknowledgement[0]);
    close(authority_fd);
#endif
    event("closed", 0);
    if (reply_fd >= 0) close(reply_fd);
    return 0;
}
