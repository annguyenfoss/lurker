/* Positive FreeBSD mount identity only. Absence never authorizes resource release. */
#include <sys/param.h>
#include <sys/mount.h>
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void string(const char *s) {
    putchar('"');
    for (const unsigned char *p = (const unsigned char *)s; *p; ++p) {
        if (*p == '"' || *p == '\\') printf("\\%c", *p);
        else if (*p < 32) printf("\\u%04x", *p);
        else putchar(*p);
    }
    putchar('"');
}

static void record(const struct statfs *s) {
    printf("{\"mount_id\":\"%d:%d\",\"fsid\":[%d,%d],\"owner\":%u,\"flags\":%llu,",
        s->f_fsid.val[0], s->f_fsid.val[1], s->f_fsid.val[0], s->f_fsid.val[1],
        (unsigned)s->f_owner, (unsigned long long)s->f_flags);
    printf("\"mountpoint\":"); string(s->f_mntonname);
    printf(",\"source\":"); string(s->f_mntfromname);
    printf(",\"fstype\":"); string(s->f_fstypename);
    printf(",\"readonly\":%s}", s->f_flags & MNT_RDONLY ? "true" : "false");
}

int main(int argc, char **argv) {
    enum { LIMIT = 4096 };
    struct statfs *rows = calloc(LIMIT, sizeof(*rows)), held;
    int fd = -1;
    if (!rows) return 1;
    if (argc == 3 && strcmp(argv[1], "--fd") == 0) {
        char *end;
        errno = 0;
        long value = strtol(argv[2], &end, 10);
        if (errno || end == argv[2] || *end || value < 0 || value > 1048576) return 2;
        fd = (int)value;
        if (fstatfs(fd, &held) != 0) { perror("fstatfs"); return 1; }
    } else if (argc != 1) return 2;
    int count = getfsstat(rows, LIMIT * sizeof(*rows), MNT_NOWAIT);
    if (count <= 0 || count >= LIMIT) {
        fprintf(stderr, "getfsstat failed or exceeded bounded inventory\n");
        free(rows); return 1;
    }
    printf("{\"schema\":1,\"query\":\"getfsstat-MNT_NOWAIT-positive-only\",\"mounts\":[");
    for (int i = 0; i < count; ++i) { if (i) putchar(','); record(&rows[i]); }
    printf("],\"held\":");
    if (fd >= 0) record(&held); else printf("null");
    puts("}");
    free(rows);
    return ferror(stdout) ? 1 : 0;
}
