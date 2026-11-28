/* Public native process metadata only; no process memory or kernel debugging. */
#include <sys/types.h>
#include <sys/sysctl.h>
#include <sys/user.h>
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
int main(int argc, char **argv)
{
    char *end;
    if (argc != 2 || getuid() != geteuid() || getuid() == 0) return 77;
    long pid = strtol(argv[1], &end, 10);
    if (*end || pid <= 0 || pid > 2147483647L) return 77;
    int mib[4] = {CTL_KERN, KERN_PROC, KERN_PROC_PID, (int)pid};
    struct kinfo_proc kp;
    size_t size = sizeof(kp);
    memset(&kp, 0, sizeof(kp));
    if (sysctl(mib, 4, &kp, &size, NULL, 0)) { perror("sysctl"); return 1; }
    /* This DragonFly KERN_PROC_PID omits zombies; ALL still exposes their
     * public wait status and parent. Never mistake that omission for exit. */
    if (!size) {
        mib[2] = KERN_PROC_ALL; mib[3] = 0;
        size_t bytes = 0;
        if (sysctl(mib, 3, NULL, &bytes, NULL, 0) || bytes > 16 * 1024 * 1024) return 1;
        bytes += 64 * sizeof(kp);
        struct kinfo_proc *all = calloc(1, bytes);
        if (!all) return 1;
        if (sysctl(mib, 3, all, &bytes, NULL, 0) || bytes % sizeof(kp)) { free(all); return 1; }
        int found = 0;
        for (size_t i = 0; i < bytes / sizeof(kp); i++) {
            if (all[i].kp_pid == pid) { kp = all[i]; found++; }
        }
        free(all);
        if (!found) { puts("{\"absent\":true}"); return 0; }
        if (found != 1) return 1;
        size = sizeof(kp);
    }
    if (size != sizeof(kp) || kp.kp_pid != pid) return 1;
    printf("{\"pid\":%d,\"ppid\":%d,\"uid\":%u,\"ruid\":%u,\"svuid\":%u,"
           "\"rgid\":%u,\"svgid\":%u,\"status\":%d,\"zombie_status\":%d,"
           "\"birth_sec\":%lld,\"birth_usec\":%ld,\"exit_status\":%u}\n",
           kp.kp_pid, kp.kp_ppid, kp.kp_uid, kp.kp_ruid, kp.kp_svuid,
           kp.kp_rgid, kp.kp_svgid, kp.kp_stat, SZOMB,
           (long long)kp.kp_start.tv_sec, kp.kp_start.tv_usec, kp.kp_exitstat);
    return 0;
}
