/* Diagnostic only: public KERN_PROC2 observations; no signals or kernel writes. */
#include <sys/types.h>
#include <sys/sysctl.h>
#include <sys/wait.h>
#include <sys/proc.h>
#include <err.h>
#include <errno.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>

static double now(void) {
    struct timespec t;
    if (clock_gettime(CLOCK_MONOTONIC, &t)) err(1, "clock_gettime");
    return t.tv_sec + t.tv_nsec / 1e9;
}
int main(int argc, char **argv) {
    if (argc != 3) return 64;
    pid_t ids[2] = {(pid_t)atoi(argv[1]), (pid_t)atoi(argv[2])};
    if (ids[0] <= 0 || ids[1] <= 0) return 64;
    printf("{\"abi_bytes\":%zu,\"uvalid_offset\":%zu,\"birth_offset\":%zu,\"realstat_offset\":%zu}\n",
        sizeof(struct kinfo_proc2), offsetof(struct kinfo_proc2,p_uvalid),
        offsetof(struct kinfo_proc2,p_ustart_sec),offsetof(struct kinfo_proc2,p_realstat));
    double start=now(); char previous[2][512]={{0}};
    while (now()-start < 20) {
        int absent=0;
        for (int i=0;i<2;i++) {
            struct kinfo_proc2 k; memset(&k,0,sizeof(k)); size_t n=sizeof(k);
            int mib[]={CTL_KERN,KERN_PROC2,KERN_PROC_PID,ids[i],sizeof(k),1};
            int rc=sysctl(mib,6,&k,&n,NULL,0), e=rc ? errno : 0;
            char s[512];
            snprintf(s,sizeof(s),"\"role\":%d,\"pid\":%d,\"rc\":%d,\"errno\":%d,\"bytes\":%zu,\"observed_pid\":%d,\"stat\":%d,\"realstat\":%llu,\"uvalid\":%lld,\"sec\":%u,\"usec\":%u",
                i,ids[i],rc,e,n,k.p_pid,k.p_stat,(unsigned long long)k.p_realstat,
                (long long)k.p_uvalid,k.p_ustart_sec,k.p_ustart_usec);
            if (strcmp(previous[i],s)) {printf("{\"t\":%.9f,%s}\n",now()-start,s);strcpy(previous[i],s);fflush(stdout);}
            if ((rc==0 && n==0) || (rc<0 && e==ESRCH)) absent++;
        }
        if (absent==2) return 0;
        struct timespec delay={0,200000}; nanosleep(&delay,NULL);
    }
    return 0;
}
