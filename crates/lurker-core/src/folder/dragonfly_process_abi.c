/* Public metadata layout only; no process memory or kernel modification. */
#include <sys/types.h>
#include <sys/user.h>
#include <stddef.h>
#include <stdio.h>
int main(void) {
    printf("%zu %zu %zu %zu %zu %zu %u\n", sizeof(struct kinfo_proc),
           offsetof(struct kinfo_proc, kp_pid), offsetof(struct kinfo_proc, kp_stat),
           offsetof(struct kinfo_proc, kp_start), sizeof(struct timeval), sizeof(enum procstat), (unsigned)SZOMB);
    return 0;
}
