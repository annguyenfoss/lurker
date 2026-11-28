/* SPDX-License-Identifier: MIT
 * Public login-user caller for the native guardian. Status supplies discovery
 * context only; a fresh live correlated reply supplies completion authority.
 * No storage/mount/crypto or LKL operation occurs in this caller.
 */
#ifndef LURKER_MACOS_GUARDIAN_CLIENT_H
#define LURKER_MACOS_GUARDIAN_CLIENT_H
#include "lkl-guardian-worker.h"
#include <sys/random.h>
static inline int lgc_request(const char *session_directory, const char *action,
                               const uint8_t *component_sha256) {
  if (!getuid() || getuid() != geteuid() || getgid() != getegid())
    return 77;
  int kind = !strcmp(action, "query") ? LFG_QUERY :
             !strcmp(action, "close") ? LFG_CLOSE :
             !strcmp(action, "retire") ? LFG_RETIRE : 0;
  if (!kind)
    return 64;
  char directory[PATH_MAX], socket_path[sizeof(((struct sockaddr_un *)0)->sun_path)];
  if (!realpath(session_directory, directory) ||
      snprintf(socket_path, sizeof socket_path, "%s/s", directory) >=
          (int)sizeof socket_path)
    return 77;
  int dir = open(directory, O_RDONLY | O_DIRECTORY | O_NOFOLLOW | O_CLOEXEC);
  struct stat st;
  if (dir < 0 || fstat(dir, &st) || st.st_uid != getuid() || (st.st_mode & 0077))
    return 77;
  int status = openat(dir, "status", O_RDONLY | O_NOFOLLOW | O_CLOEXEC);
  if (status < 0 || fstat(status, &st) || !S_ISREG(st.st_mode) ||
      st.st_uid != getuid() || (st.st_mode & 0077) || st.st_nlink != 1 ||
      st.st_size != LFG_FRAME_SIZE)
    return 77;
  uint8_t bytes[LFG_FRAME_SIZE], again[LFG_FRAME_SIZE], boot[16];
  struct lfg_message context, request, reply;
  if (pread(status, bytes, sizeof bytes, 0) != sizeof bytes ||
      pread(status, again, sizeof again, 0) != sizeof again ||
      memcmp(bytes, again, sizeof bytes) ||
      lfg_decode(&context, bytes, sizeof bytes) != LFG_OK ||
      context.uid != getuid() || context.source_kind != LFG_SOURCE_REGULAR ||
      context.status_dev != (uint64_t)st.st_dev ||
      context.status_ino != (uint64_t)st.st_ino ||
      (component_sha256 && memcmp(component_sha256, context.component_sha256, 32)) ||
      lgw_boot(boot) || memcmp(boot, context.boot_id, 16) ||
      close(status) || close(dir))
    return 77;
  request = context;
  request.kind = (uint16_t)kind;
  request.state = LFG_REQUEST;
  request.flags = request.error = request.latched_error = request.error_stage = 0;
  request.completed_checks = 0;
  request.wait_kind = request.wait_value = 0;
  request.sequence = 0;
  if (getentropy(request.request_nonce, sizeof request.request_nonce))
    return 77;
  int rc;
  if (kind != LFG_RETIRE) {
    rc = lg_call(socket_path, &request, &reply, lg_milliseconds() + 3000);
  } else {
    int fd = socket(AF_UNIX, SOCK_STREAM, 0);
    struct sockaddr_un address = {.sun_family = AF_UNIX};
    address.sun_len = sizeof(address);
    strcpy(address.sun_path, socket_path);
    if (fd < 0 || fcntl(fd, F_SETFD, FD_CLOEXEC) ||
        connect(fd, (struct sockaddr *)&address, sizeof(address)))
      return 77;
    rc = lgs_terminal_exchange(fd, &request, &reply, lg_milliseconds() + 5000);
    if (close(fd))
      rc = -1;
  }
  if (rc) {
    fprintf(stderr, "GUARDIAN_CLIENT refused action=%s errno=%d\n", action, errno);
    return 1;
  }
  fprintf(stderr, "GUARDIAN_CLIENT live_reply state=%u error=%u wait=%u:%u terminal_exit0=%d\n",
          reply.state, reply.latched_error, reply.wait_kind, reply.wait_value,
          kind == LFG_RETIRE);
  if (lfg_encode(bytes, sizeof bytes, &reply) != LFG_OK ||
      fwrite(bytes, 1, sizeof bytes, stdout) != sizeof bytes || fflush(stdout))
    return 1;
  return 0;
}
#endif
