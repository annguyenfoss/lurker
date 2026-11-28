#ifndef LURKER_DRAGONFLY_CRYFS_MANAGED_H
#define LURKER_DRAGONFLY_CRYFS_MANAGED_H
#include <stddef.h>
struct fuse_operations;
#ifdef __cplusplus
extern "C" {
#endif
int df_cryfs_bootstrap(int argc, const char *argv[]);
int df_cryfs_finish(int status);
const char *df_cryfs_original_source(void);
int df_cryfs_fuse_main(int argc, char **argv, const struct fuse_operations *ops,
                       size_t ops_size, void *data);
void df_cryfs_request_close(void);
#ifdef __cplusplus
}
#endif
#endif
