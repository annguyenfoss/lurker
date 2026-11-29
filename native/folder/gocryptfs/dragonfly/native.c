/* Thin bindings to installed DragonFly headers. No encryption, daemon, custom
 * allocator, force-unmount or process-control interface lives in this tool. */
#include <sys/param.h>
#include <sys/types.h>
#include <sys/mount.h>
#include <sys/stat.h>
#include <sys/sysctl.h>
#include <sys/user.h>
#include <vfs/fuse/fuse_mount.h>
#include <errno.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

static int fail(const char *what)
{
    fprintf(stderr, "%s: %s\n", what, strerror(errno));
    return 1;
}

static int mounted_failure(const char *what)
{
    fail(what);
    return 3; /* mount succeeded; identity observation is unconfirmed */
}

static int number(const char *value, int minimum)
{
    char *end;
    errno = 0;
    long result = strtol(value, &end, 10);
    if (!*value || *end || errno || result < minimum || result > INT_MAX) return -1;
    return (int)result;
}

static void print_mount(const struct statfs *entry);

static int process(int pid)
{
    int mib[4] = {CTL_KERN, KERN_PROC, KERN_PROC_PID, pid};
    struct kinfo_proc kp;
    size_t size = sizeof(kp);
    memset(&kp, 0, sizeof(kp));
    if (sysctl(mib, 4, &kp, &size, NULL, 0)) return fail("process query");
    /* KERN_PROC_PID can omit zombies. Inspect the public process table before
     * deciding whether the identity is absent; no /dev/kmem or memory reads. */
    if (!size) {
        mib[2] = KERN_PROC_ALL;
        size_t bytes = 0;
        if (sysctl(mib, 3, NULL, &bytes, NULL, 0)) return fail("process table size");
        if (bytes > 16 * 1024 * 1024) { errno = EOVERFLOW; return fail("process table bound"); }
        bytes += 64 * sizeof(kp);
        struct kinfo_proc *all = calloc(1, bytes);
        if (!all) return fail("process table allocation");
        if (sysctl(mib, 3, all, &bytes, NULL, 0) || bytes % sizeof(kp)) {
            free(all); return fail("process table query");
        }
        unsigned found = 0;
        for (size_t i = 0; i < bytes / sizeof(kp); i++) {
            if (all[i].kp_pid == pid) { kp = all[i]; found++; }
        }
        free(all);
        if (!found) { puts("{\"absent\":true}"); return 0; }
        if (found != 1) { errno = EIO; return fail("process table identity"); }
        size = sizeof(kp);
    }
    if (size != sizeof(kp) || kp.kp_pid != pid || kp.kp_start.tv_sec <= 0) {
        errno = EIO; return fail("process identity");
    }
    printf("{\"pid\":%d,\"ppid\":%d,\"uid\":%u,\"ruid\":%u,\"svuid\":%u,"
           "\"rgid\":%u,\"svgid\":%u,\"zombie\":%s,\"birth_sec\":%lld,\"birth_usec\":%ld}\n",
           kp.kp_pid, kp.kp_ppid, kp.kp_uid, kp.kp_ruid, kp.kp_svuid,
           kp.kp_rgid, kp.kp_svgid, kp.kp_stat == SZOMB ? "true" : "false",
           (long long)kp.kp_start.tv_sec, kp.kp_start.tv_usec);
    return 0;
}

static int mount_fd(int fusefd, int targetfd, int owner, const char *source)
{
    struct stat held, device, target, alias;
    char link[PATH_MAX];
    struct statfs dimensions;
    if (*source != '/' || strlen(source) >= sizeof(dimensions.f_mntfromname) ||
        lstat(source, &alias) || !S_ISLNK(alias.st_mode) || alias.st_uid != 0 ||
        readlink(source, link, sizeof(link)) != 9 || memcmp(link, "/dev/fuse", 9)) {
        errno = EINVAL; return fail("protected native FUSE source alias");
    }
    if (fstat(fusefd, &held) || stat(source, &device) || fstat(targetfd, &target))
        return fail("mount descriptors");
    if (!S_ISCHR(held.st_mode) || held.st_rdev != device.st_rdev ||
        !S_ISDIR(target.st_mode) || target.st_uid != (uid_t)owner || (target.st_mode & 077)) {
        errno = EPERM; return fail("mount descriptor ownership");
    }
    if (fchdir(targetfd)) return fail("held mount directory");
    char initial[PATH_MAX];
    if (!getcwd(initial, sizeof(initial))) return fail("held mount path");
    if (strlen(initial) >= sizeof(dimensions.f_mntonname)) {
        errno = ENAMETOOLONG; return fail("native mount table path limit");
    }
    struct fuse_mount_info info = {
        .flags = FUSE_MOUNT_DEFAULT_PERMISSIONS | FUSE_MOUNT_ALLOW_OTHER,
        .fd = fusefd,
        .max_read = 0,
        .subtype = NULL,
        /* Native fuse_mount resolves this as a device pathname, just as the
         * base mount_fusefs tool does. FSID identifies the individual mount. */
        .from = (char *)source,
    };
    /* The native mount waits for the actual FUSE INIT response. The engine
     * remains an ordinary caller process on the other side of this descriptor. */
    if (mount("fuse", ".", MNT_NOSUID | MNT_NODEV | MNT_NOEXEC, &info)) {
        fail("native FUSE mount");
        return 2; /* the native mount syscall failed */
    }
    /* getcwd follows the held target, including an ancestor rename. Bind the
     * successful syscall to a positive native row, never a guessed path label. */
    for (unsigned attempt = 0; attempt < 16; attempt++) {
        char before[PATH_MAX], after[PATH_MAX];
        if (!getcwd(before, sizeof(before))) return mounted_failure("mounted target path");
        struct statfs *entries, *found = NULL;
        int count = getmntinfo(&entries, MNT_NOWAIT);
        if (count <= 0) return mounted_failure("mounted native table");
        unsigned matches = 0;
        for (int i = 0; i < count; i++) {
            if (!strcmp(entries[i].f_mntonname, before) &&
                !strcmp(entries[i].f_mntfromname, source) &&
                !strcmp(entries[i].f_fstypename, "fuse") && !(entries[i].f_flags & MNT_RDONLY)) {
                found = &entries[i]; matches++;
            }
        }
        if (!getcwd(after, sizeof(after))) return mounted_failure("mounted target path");
        if (matches == 1 && !strcmp(before, after)) {
            print_mount(found); putchar('\n'); return 0;
        }
    }
    errno = ESTALE;
    return mounted_failure("mounted target identity unconfirmed; preserve worker and mount");
}

static void quoted(const char *value)
{
    putchar('"');
    for (const unsigned char *p = (const unsigned char *)value; *p; p++) {
        if (*p == '"' || *p == '\\') { putchar('\\'); putchar(*p); }
        else if (*p < 32) printf("\\u%04x", *p);
        else putchar(*p);
    }
    putchar('"');
}

static void print_mount(const struct statfs *entry)
{
    printf("{\"fsid\":\"");
    const unsigned char *fsid = (const unsigned char *)&entry->f_fsid;
    for (size_t n = 0; n < sizeof(entry->f_fsid); n++) printf("%02x", fsid[n]);
    printf("\",\"source\":"); quoted(entry->f_mntfromname);
    printf(",\"target\":"); quoted(entry->f_mntonname);
    printf(",\"filesystem\":"); quoted(entry->f_fstypename);
    printf(",\"readonly\":%s}", entry->f_flags & MNT_RDONLY ? "true" : "false");
}

static int mount_table(void)
{
    struct statfs *entries;
    int count = getmntinfo(&entries, MNT_NOWAIT);
    if (count <= 0) return fail("native mount table");
    putchar('[');
    for (int i = 0; i < count; i++) {
        if (i) putchar(',');
        print_mount(&entries[i]);
    }
    puts("]");
    return 0;
}

static int held_identity(const char *path, int fd)
{
    struct statfs held, named;
    struct stat a, b;
    if (fstatfs(fd, &held) || statfs(path, &named) || fstat(fd, &a) || lstat(path, &b))
        return fail("held mount identity");
    if (a.st_dev != b.st_dev || a.st_ino != b.st_ino ||
        strcmp(held.f_fstypename, "fuse") || strcmp(named.f_fstypename, "fuse") ||
        strcmp(held.f_mntonname, path) || strcmp(named.f_mntonname, path) ||
        strcmp(held.f_mntfromname, named.f_mntfromname) ||
        (held.f_flags & MNT_RDONLY) || (named.f_flags & MNT_RDONLY)) {
        errno = ESTALE; return fail("held/path mount mismatch");
    }
    /* statfs redacts FSID for a caller. Bind the positive cached native table
     * to both held/path metadata, not to a fabricated foreign mount ID. */
    int count = getfsstat(NULL, 0, MNT_NOWAIT);
    if (count < 0 || count > 65536) return fail("cached mount count");
    size_t size = (size_t)(count + 16) * sizeof(struct statfs);
    struct statfs *rows = calloc(1, size);
    if (!rows) return fail("cached mount allocation");
    count = getfsstat(rows, size, MNT_NOWAIT);
    if (count < 0 || (size_t)count > size / sizeof(*rows)) {
        free(rows); return fail("cached mount table");
    }
    unsigned found = 0;
    fsid_t fsid = {{0}};
    for (int i = 0; i < count; i++) {
        if (!strcmp(rows[i].f_mntonname, path) &&
            !strcmp(rows[i].f_mntfromname, held.f_mntfromname) &&
            !strcmp(rows[i].f_fstypename, "fuse") && !(rows[i].f_flags & MNT_RDONLY)) {
            fsid = rows[i].f_fsid; found++;
        }
    }
    free(rows);
    if (found != 1 || a.st_dev != (dev_t)(uint32_t)fsid.val[0]) {
        errno = ESTALE; return fail("held/cached mount mismatch");
    }
    printf("{\"mount_id\":\"");
    const unsigned char *bytes = (const unsigned char *)&fsid;
    for (size_t i = 0; i < sizeof(fsid); i++) printf("%02x", bytes[i]);
    printf("\",\"source\":"); quoted(held.f_mntfromname);
    puts(",\"fstype\":\"fuse\",\"held_and_path_identity_equal\":true,\"readonly\":false}");
    return 0;
}

static int unmount_fd(const char *hex, int parentfd, const char *leaf, const char *source)
{
    fsid_t expected;
    if (strlen(hex) != sizeof(expected) * 2 || !*leaf || strchr(leaf, '/') ||
        !strcmp(leaf, ".") || !strcmp(leaf, "..")) {
        errno = EINVAL; return fail("unmount identity");
    }
    unsigned char *bytes = (unsigned char *)&expected;
    for (size_t i = 0; i < sizeof(expected); i++) {
        unsigned value;
        if (strspn(hex + 2 * i, "0123456789abcdef") != strlen(hex + 2 * i) ||
            sscanf(hex + 2 * i, "%2x", &value) != 1) {
            errno = EINVAL; return fail("unmount fsid");
        }
        bytes[i] = value;
    }
    struct stat parent;
    if (fstat(parentfd, &parent)) return fail("unmount parent");
    if (!S_ISDIR(parent.st_mode)) { errno = ENOTDIR; return fail("unmount parent"); }
    if (fchdir(parentfd)) return fail("held unmount parent");
    char cwd[PATH_MAX], target[PATH_MAX];
    if (!getcwd(cwd, sizeof(cwd))) return fail("unmount parent path");
    int length = snprintf(target, sizeof(target), "%s%s%s", cwd, strcmp(cwd, "/") ? "/" : "", leaf);
    if (length < 0 || (size_t)length >= sizeof(target)) {
        errno = ENAMETOOLONG; return fail("unmount target path");
    }
    struct statfs *mounts;
    int count = getmntinfo(&mounts, MNT_NOWAIT), found = 0;
    if (count <= 0) return fail("native mount table");
    for (int i = 0; i < count; i++) {
        if (!memcmp(&mounts[i].f_fsid, &expected, sizeof(expected)) &&
            !strcmp(mounts[i].f_mntonname, target) && !strcmp(mounts[i].f_fstypename, "fuse") &&
            !strcmp(mounts[i].f_mntfromname, source)) found++;
    }
    if (found != 1) { errno = ESTALE; return fail("owned unmount fsid"); }
    /* Resolve relative to the held parent. A mounted leaf cannot be renamed
     * by its unprivileged owner; a renamed ancestor cannot redirect this call. */
    if (unmount(leaf, 0)) return fail("normal native unmount");
    return 0;
}

int main(int argc, char **argv)
{
    if (getuid() != geteuid()) return 77;
    if (argc == 2 && !strcmp(argv[1], "--version")) {
        puts("lurker DragonFly native folder adapter 4"); return 0;
    }
    if (argc == 3 && !strcmp(argv[1], "process")) {
        int pid = number(argv[2], 1);
        return pid < 0 ? 64 : process(pid);
    }
    if (argc == 2 && !strcmp(argv[1], "mounts")) return mount_table();
    if (argc == 4 && !strcmp(argv[1], "identity")) {
        int fd = number(argv[3], 3);
        return fd < 0 ? 64 : held_identity(argv[2], fd);
    }
    if (getuid() != 0) return 77;
    if (argc == 6 && !strcmp(argv[1], "mount")) {
        int fusefd = number(argv[2], 3), targetfd = number(argv[3], 3), owner = number(argv[4], 1);
        return fusefd < 0 || targetfd < 0 || owner < 0 ? 64 : mount_fd(fusefd, targetfd, owner, argv[5]);
    }
    if (argc == 6 && !strcmp(argv[1], "unmount")) {
        int parentfd = number(argv[3], 3);
        return parentfd < 0 ? 64 : unmount_fd(argv[2], parentfd, argv[4], argv[5]);
    }
    return 64;
}
