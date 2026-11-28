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

static pid_t worker;
static int reaped, worker_status, statefd, reply_fd = -1, unmounted;
static struct stat source_identity;
static fsid_t mounted_fsid;
static char target[80], label[80];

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

static void birth(void)
{
    int mib[4] = {CTL_KERN, KERN_PROC, KERN_PROC_PID, worker};
    struct kinfo_proc kp;
    size_t length = sizeof(kp);
    memset(&kp, 0, sizeof(kp));
    if (sysctl(mib, 4, &kp, &length, NULL, 0) || length != sizeof(kp) ||
        kp.kp_pid != worker || kp.kp_start.tv_sec <= 0) die("worker_birth_unknown");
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
    int count = getfsstat(NULL, 0, MNT_NOWAIT), found = 0;
    if (count < 0 || count > 65536) return 0;
    size_t size = (size_t)(count + 16) * sizeof(struct statfs);
    struct statfs *rows = calloc(1, size);
    if (!rows) return 0;
    count = getfsstat(rows, size, MNT_NOWAIT);
    if (count < 0 || (size_t)count > size / sizeof(*rows)) { free(rows); return 0; }
    for (int i = 0; i < count; i++) {
        struct statfs *s = rows + i;
        if (strncmp(s->f_mntonname, target, sizeof(s->f_mntonname)) ||
            strncmp(s->f_mntfromname, label, sizeof(s->f_mntfromname)) ||
            strncmp(s->f_fstypename, "fuse", sizeof(s->f_fstypename)) ||
            (s->f_flags & MNT_RDONLY)) continue;
        if (capture) mounted_fsid = s->f_fsid;
        if (memcmp(&mounted_fsid, &s->f_fsid, sizeof(fsid_t)) == 0) found++;
    }
    free(rows);
    return found == 1;
}

static int ready(int fd, const char *expected)
{
    char bytes[6];
    size_t used = 0;
    for (int attempts = 0; attempts < 450 && used < sizeof(bytes); attempts++) {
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

#ifdef BROKER_HELD_CLOSE_CONTROL
/* Ordinary native API control, not a product fallback for unsafe ancestry.
 * The child alone pins the mounted root as cwd. The parent closes its duplicate
 * before allowing the syscall, so any EBUSY is not caused by a parent-held FD.
 */
static int held_close_control(void)
{
    struct statfs identity;
    int fd = open(target, O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC);
    if (fd < 0 || fstatfs(fd, &identity) ||
        memcmp(&identity.f_fsid, &mounted_fsid, sizeof(fsid_t))) die("held_close_identity");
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
        observed[0] = unmount(".", 0);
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
    return 0;
}
#endif

static int request_close(void)
{
    if (!unmounted) {
        if (!mount_identity(0)) { event("mount_identity_unknown_retained", ESTALE); return 0; }
        event("unmount_enter", 0);
#ifdef BROKER_HELD_CLOSE_CONTROL
        if (!held_close_control()) {
#endif
        if (unmount(target, 0)) { event("close_refused_retained", errno); return 0; }
#ifdef BROKER_HELD_CLOSE_CONTROL
        }
#endif
        unmounted = 1;
    }
    for (int i = 0; i < 450 && !child_done(); i++) {
        struct timespec delay = {0, 100000000}; nanosleep(&delay, NULL);
    }
    if (!reaped || !WIFEXITED(worker_status) || WEXITSTATUS(worker_status)) {
        event("worker_close_unconfirmed_retained", reaped ? worker_status : EBUSY);
        return 0;
    }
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
     * ENGINE is executed only after the irreversible caller drop.
     */
    if (getuid() || geteuid()) { errno = EPERM; die("usage_or_privilege"); }
    if (signal(SIGPIPE, SIG_IGN) == SIG_ERR) die("signal_setup");
    if (argc == 3 && !strcmp(argv[1], "--close")) return reconnect_close(argv[2]);
    if (argc != 4) { errno = EINVAL; die("usage"); }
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
    umask(077);
    if (mkdir(argv[2], 0711) || chmod(argv[2], 0711)) die("state_create");
    statefd = anchored(argv[2], 0);
    if (statefd < 0 || mkdirat(statefd, "m", 0000)) die("target_create");
    int held_target = openat(statefd, "m", O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC);
    if (held_target < 0) die("target_hold");
    if (snprintf(target, sizeof(target), "%s/m", argv[2]) >= (int)sizeof(target) ||
        snprintf(label, sizeof(label), "%s/fuse", argv[2]) >= (int)sizeof(label)) die("path_length");
    if (symlinkat("/dev/fuse", statefd, "fuse")) die("label_create");
    int fuse = open("/dev/fuse", O_RDWR | O_CLOEXEC);
    if (fuse < 0) die("fuse_open");
    int input[2], acknowledgement[2];
    if (pipe(input) || pipe(acknowledgement)) die("pipe_create");
    int log = openat(statefd, "engine.log", O_WRONLY | O_CREAT | O_EXCL | O_NOFOLLOW, 0600);
    if (log < 0) die("engine_log");
    /* Copy desired inherited descriptors above all fixed child descriptor slots. */
    int fds[4] = {fuse, source, acknowledgement[1], input[0]};
    for (int i = 0; i < 4; i++) if ((fds[i] = fcntl(fds[i], F_DUPFD_CLOEXEC, 16)) < 0) die("fd_hold");
    struct rlimit core = {0, 0};
    if (setrlimit(RLIMIT_CORE, &core)) die("core_limit");
    worker = fork();
    if (worker < 0) die("fork");
    if (!worker) {
        if (dup2(log, 1) < 0 || dup2(log, 2) < 0 || dup2(fds[3], 0) < 0 ||
            dup2(fds[0], 3) < 0 || dup2(fds[1], 4) < 0 || dup2(fds[2], 5) < 0) _exit(125);
        closefrom(6);
        if (setgroups(1, &gid) || setresgid(gid, gid, gid) || setresuid(uid, uid, uid) ||
            getuid() != uid || geteuid() != uid || getgid() != gid || getegid() != gid ||
            setuid(0) == 0 || errno != EPERM || fchdir(4)) _exit(126);
        char home_env[sizeof(home) + 6];
        snprintf(home_env, sizeof(home_env), "HOME=%s", home);
        char *env[] = {"PATH=/usr/bin:/bin", home_env, "GOMAXPROCS=1",
                       "LURKER_GOC_HELD_SOURCE_FD=4", "LURKER_GOC_READY_FD=5", NULL};
        char *args[] = {argv[3], "-fg", "-noprealloc", ".", "/dev/fd/3", NULL};
        execve(argv[3], args, env);
        _exit(127);
    }
    for (int i = 0; i < 4; i++) close(fds[i]);
    close(input[0]); close(acknowledgement[1]); close(log); close(enginefd);
    birth();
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
    if (!ready(acknowledgement[0], "LDFA1\n")) {
        event("authentication_unconfirmed_no_mount", 0);
        if (child_done()) return 1;
        for (;;) pause();
    }
    struct fuse_mount_info info;
    memset(&info, 0, sizeof(info));
    info.flags = FUSE_MOUNT_DEFAULT_PERMISSIONS | FUSE_MOUNT_ALLOW_OTHER;
    info.fd = fuse; info.from = label;
    if (mount("fuse", target, MNT_NOSUID | MNT_NODEV | MNT_NOEXEC, &info)) die("mount_failed");
    int confirmed = mount_identity(1) && ready(acknowledgement[0], "LDFG1\n") && mount_identity(0);
    close(acknowledgement[0]);
    if (confirmed) {
        printf("{\"event\":\"mounted\",\"fsid0\":%d,\"fsid1\":%d,\"pid\":%d}\n",
               mounted_fsid.val[0], mounted_fsid.val[1], (int)worker); fflush(stdout);
    } else event("startup_unconfirmed_retained", 0);
    int listener = control_socket(argv[2], 1);
    int stdin_open = 1, closed = 0;
    char command[16];
    while (!closed) {
        struct pollfd fds_poll[2] = {{stdin_open ? 0 : -1, POLLIN | POLLHUP, 0},
                                    {listener, POLLIN, 0}};
        int n = poll(fds_poll, 2, 500);
        if (n < 0 && errno == EINTR) continue;
        if (n < 0) die("control_poll");
        (void)child_done();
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
    close(fuse); close(held_target); close(source); close(statefd); close(listener);
    event("closed", 0);
    if (reply_fd >= 0) close(reply_fd);
    return 0;
}
