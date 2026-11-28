/* SPDX-License-Identifier: MIT
 * Isolated pilot client: component identity is independently checked by the
 * controller against the built driver. The production entry pins its own hash.
 */
#include "../guardian-client.h"
#include <signal.h>
int main(int argc, char **argv) {
  if (argc == 5 && !strcmp(argv[1], "signal-worker")) {
    char *end[3];
    unsigned long long pid = strtoull(argv[2], &end[0], 10);
    unsigned long long sec = strtoull(argv[3], &end[1], 10);
    unsigned long long usec = strtoull(argv[4], &end[2], 10);
    struct lg_process process;
    if (!getuid() || getuid() != geteuid() || getgid() != getegid() ||
        !*argv[2] || !*argv[3] || !*argv[4] ||
        *end[0] || *end[1] || *end[2] || pid > LFG_MAX_PID ||
        !sec || usec >= 1000000 || lg_process_snapshot((pid_t)pid, &process) ||
        process.uid != getuid() || !lg_same_process(&process, pid, sec, usec))
      return 77;
    /* Test-only cooperative signal, to the live native identity returned by
     * this controller's owned guardian. Never signal a persisted PID alone. */
    return kill(process.pid, SIGTERM) ? 1 : 0;
  }
  return argc == 3 ? lgc_request(argv[1], argv[2], NULL) : 64;
}
