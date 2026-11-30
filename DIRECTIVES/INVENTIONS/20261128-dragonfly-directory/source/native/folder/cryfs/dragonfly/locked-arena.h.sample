/* CryFS caller bootstrap candidate. Key bytes stay in one prelocked mapping. */
#ifndef LURKER_DRAGONFLY_LOCKED_ARENA_H
#define LURKER_DRAGONFLY_LOCKED_ARENA_H
#include <stddef.h>
#include <sys/types.h>
#ifdef __cplusplus
extern "C" {
#endif
enum { DF_KEY_SLOT_BYTES = 4096, DF_KEY_SLOTS = 256 };
int df_key_arena_init(void);
int df_key_arena_caller(uid_t uid, gid_t gid);
void *df_key_arena_allocate(size_t bytes);
int df_key_arena_release(void *data, size_t bytes);
int df_key_arena_close(void);
#ifdef __cplusplus
}
#endif
#endif
