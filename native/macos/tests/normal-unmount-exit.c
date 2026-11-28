/* SPDX-License-Identifier: MIT
 * Native recovery observer when the original disposable-backing controller has
 * already exited. No signal/force/crypto/LKL operation. Register the actual
 * native PID/birth exit status before ordinary OS unmount; absence is no proof.
 */
#include "../lkl-guardian.h"
#include <inttypes.h>
#include <libproc.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/event.h>
#include <sys/mount.h>
extern char **environ;

int main(int argc, char **argv) {
  if (argc != 5 || getuid() != 501 || geteuid() != getuid() || getgid() != getegid())
    return 77;
  char *end;
  unsigned long long pid = strtoull(argv[1], &end, 10);
  if (!*argv[1] || *end || !pid || pid > LFG_MAX_PID)
    return 77;
  unsigned long long dev = strtoull(argv[2], &end, 10);
  if (!*argv[2] || *end)
    return 77;
  char point[PATH_MAX], source[PATH_MAX];
  if (!realpath(argv[3], point) || !realpath(argv[4], source) ||
      strncmp(point, "/private/tmp/lurker-boundary-", 29))
    return 77;
  struct stat st;
  struct statfs fs;
  struct lg_process before, after;
  char executable[PATH_MAX];
  if (proc_pidpath((int)pid, executable, sizeof executable) <= 0 ||
      strcmp(executable, "/usr/local/libexec/lurker-filesystems/fuse-ext2-macfuse") ||
      stat(point, &st) || st.st_uid != getuid() || (uint64_t)st.st_dev != dev ||
      statfs(point, &fs) || strcmp(fs.f_mntonname, point) ||
      strcmp(fs.f_mntfromname, source) || strncmp(fs.f_fstypename, "macfuse", 7) ||
      lg_process_snapshot((pid_t)pid, &before) || before.uid != getuid())
    return 77;
  int queue = kqueue();
  struct kevent event;
  EV_SET(&event, pid, EVFILT_PROC, EV_ADD | EV_ENABLE | EV_ONESHOT,
         NOTE_EXIT | NOTE_EXITSTATUS, 0, NULL);
  if (queue < 0 || fcntl(queue, F_SETFD, FD_CLOEXEC) ||
      kevent(queue, &event, 1, NULL, 0, NULL) ||
      lg_process_snapshot((pid_t)pid, &after) ||
      !lg_same_process(&after, before.pid, before.sec, before.usec))
    return 77;
  char *command[] = {"/sbin/umount", point, NULL};
  pid_t child;
  int status;
  if (posix_spawn(&child, command[0], NULL, NULL, command, environ) ||
      waitpid(child, &status, 0) != child || !WIFEXITED(status) || WEXITSTATUS(status))
    return 1;
  struct timespec timeout = {.tv_sec = 30};
  int count;
  do { count = kevent(queue, NULL, 0, &event, 1, &timeout); }
  while (count < 0 && errno == EINTR);
  int exit_status = (int)event.data;
  if (count != 1 || event.ident != pid || event.filter != EVFILT_PROC ||
      (event.flags & EV_ERROR) ||
      (event.fflags & (NOTE_EXIT | NOTE_EXITSTATUS)) != (NOTE_EXIT | NOTE_EXITSTATUS) ||
      !WIFEXITED(exit_status) || WEXITSTATUS(exit_status) || close(queue))
    return 1;
  printf("{\"actual_driver_pid\":%llu,\"birth\":[%" PRIu64 ",%" PRIu64
         "],\"native_exit_wait\":[1,0],\"ordinary_unmount_child_wait\":[1,0]}\n",
         pid, before.sec, before.usec);
  return 0;
}
