/* SPDX-License-Identifier: MIT
 * FreeBSD native guardian service composition. Shared lfgr owns every state
 * transition and actual child wait. Native callbacks supply ready/absence proof.
 * No LKL, FUSE, unmount, signal or encryption operation lives here.
 * Native bootstrap/real worker integration remains a separate boundary.
 */
#ifndef LURKER_FREEBSD_LKL_GUARDIAN_SERVICE_H
#define LURKER_FREEBSD_LKL_GUARDIAN_SERVICE_H
#include "../../lkl/guardian-runtime.h"
#include "guardian-platform.h"
#include <sys/file.h>

struct lfbs_native {
    void *context;
    uint64_t underlay_dev,underlay_ino;
    int (*ready)(void *,const struct lfg_message *,const struct lfg_message *);
    int (*absent)(void *,const struct lfg_message *);
};
struct lfbs_binding {
    struct lfbg_source source;
    struct lfbg_status_identity status;
    struct lfbs_native native;
    uid_t guardian_uid,payload_uid;
    int root_provider;
    int native_fuse_fd;
};
struct lfbs_service {
    struct lfgr_guardian guardian;
    struct lfbs_binding binding;
    struct lfbg_endpoint endpoint;
    struct lfbg_process owner,worker;
    struct lfbg_stream progress;
    pid_t owned_child;
    int progress_fd;
    int runtime_ready,launch_error,channel_eof,last_persisted_error;
    uint8_t partial[LFG_FRAME_SIZE];
    size_t partial_bytes;
    int64_t started,partial_started,close_started;
    unsigned startup_ms,frame_ms,completion_ms,rpc_ms;
    unsigned public_replies,public_refusals,public_send_errors,public_close_errors;
    int terminal_retire,terminal_executable_fd,terminal_done,terminal_error;
    uid_t public_uid;
    int (*native_bootstrap)(void *,const struct lfg_message *);
    void *native_bootstrap_context;
};

static inline int lfbs_source_metadata(const struct lfbs_binding *binding,int fd,struct stat *metadata) {
    if(getuid()!=binding->guardian_uid || geteuid()!=binding->guardian_uid) {errno=EPERM;return -1;}
    int flags=fcntl(fd,F_GETFL);
    if(flags<0 || fstat(fd,metadata)<0)return -1;
    if((flags&(O_ACCMODE|O_APPEND))!=O_RDWR){errno=EPERM;return -1;}
    if(binding->root_provider) {
        if(binding->guardian_uid || !binding->payload_uid || !S_ISCHR(metadata->st_mode) ||
            metadata->st_uid || (metadata->st_mode&0022) || !metadata->st_rdev) {errno=EPERM;return -1;}
    } else {
        if(lfbg_private_regular(fd,metadata)<0)return -1;
        if((metadata->st_mode&07777)!=0600 || metadata->st_uid!=binding->payload_uid) {errno=EPERM;return -1;}
    }
    return 0;
}

static inline int lfbs_source(void *opaque,int fd,const struct lfg_message *m) {
    struct lfbs_binding *binding=opaque;
    struct lfbg_source now;
    struct stat metadata;
    if (lfbs_source_metadata(binding,fd,&metadata)<0 ||
        lfbg_source_capture(fd,&now)<0) return -1;
    if (!lfbg_source_same(&binding->source,&now) ||
        m->source_dev!=now.device || m->source_ino!=now.inode ||
        m->source_size!=now.bytes || m->source_rdev!=now.rdev ||
        m->source_kind!=now.kind || m->source_logical_sector!=now.logical_sector ||
        m->source_physical_sector!=now.physical_sector || m->uid!=binding->payload_uid ||
        (binding->root_provider && (now.logical_sector!=512 || now.physical_sector))) {
        errno=ESTALE;return -1;
    }
    return 0;
}
static inline int lfbs_status(void *opaque,int fd,const struct lfg_message *m) {
    struct lfbs_binding *binding=opaque;
    if (lfbg_status_check(fd,&binding->status)<0) return -1;
    if (m->status_dev!=binding->status.device ||
        m->status_ino!=binding->status.inode || m->uid!=binding->payload_uid ||
        binding->status.uid!=binding->guardian_uid) {
        errno=ESTALE;return -1;
    }
    return 0;
}
static inline int lfbs_ready(void *opaque,const struct lfg_message *expected,
                              const struct lfg_message *observed) {
    struct lfbs_binding *binding=opaque;
    if (observed->native_id[2]!=binding->native.underlay_dev ||
        observed->native_id[3]!=binding->native.underlay_ino) {
        errno=ESTALE;return -1;
    }
    return binding->native.ready(binding->native.context,expected,observed);
}
static inline int lfbs_absent(void *opaque,const struct lfg_message *m) {
    struct lfbs_binding *binding=opaque;
    return binding->native.absent(binding->native.context,m);
}
static inline int lfbs_flush(void *opaque,int fd,const struct lfg_message *m) {
    struct lfbs_binding *binding=opaque;
    if (lfbs_source(opaque,fd,m)<0) return -1;
    return lfbg_source_flush(fd,&binding->source);
}
static inline int lfbs_close_source(void *opaque,int *fd,
                                     const struct lfg_message *m) {
    struct lfbs_binding *binding=opaque;
    if (!fd || lfbs_source(opaque,*fd,m)<0) return -1;
    if(binding->native_fuse_fd>=0) {
        if(!binding->root_provider || lfbg_native_fuse_fd(binding->native_fuse_fd)<0) {
            errno=EPERM;return -1;
        }
        int native=binding->native_fuse_fd;binding->native_fuse_fd=-1;
        if(close(native)<0)return -1; /* no uncertain close is ever retried */
    }
    return lfbg_source_close(fd);
}
static inline int lfbs_persist(void *opaque,int fd,const struct lfg_message *m) {
    struct lfbs_binding *binding=opaque;
    if (lfbs_status(opaque,fd,m)<0) return -1;
    return lfbg_status_persist(fd,&binding->status,m);
}
static const struct lfgr_ops lfbs_ops={lfbs_source,lfbs_status,lfbs_ready,
    lfbs_absent,lfbs_flush,lfbs_close_source,lfbs_persist};

static inline int lfbs_persist_current(struct lfbs_service *service) {
    struct lfgr_guardian *g=&service->guardian;
    int rc=g->ops->persist_status(g->native,g->status_fd,&g->current);
    if (rc) {
        lfgr_fail(g,lfgr_native_error(rc),LFGR_S_STATUS);return -1;
    }
    return 0;
}

/* Same bounded scheduling/persistence policy as the reviewed Mac lgs_service.
 * FreeBSD receives per-write SCM_CREDS2 and preserves partial frame state across
 * event steps. Drain queued complete frames/EOF before owned waitpid, including
 * a still-unreaped child's authenticated zombie. EOF never proves successful exit.
 */
static inline void lfbs_progress(struct lfbs_service *service) {
    if (service->channel_eof) return;
    for (unsigned frames=0;frames<8;) {
        ssize_t n=lfbg_receive_piece(&service->progress,
            service->partial+service->partial_bytes,
            sizeof(service->partial)-service->partial_bytes);
        if (n==LFBG_PIECE_PENDING) return;
        if (n<0) {
            lfgr_fail(&service->guardian,errno?errno:EIO,LFGR_S_WORKER);
            service->channel_eof=1;return;
        }
        if (!n) {
            service->channel_eof=1;
            if (service->partial_bytes)
                lfgr_fail(&service->guardian,EPROTO,LFGR_S_WORKER);
            lfgr_channel_closed(&service->guardian);return;
        }
        if (!service->partial_bytes && lfbg_now_ms(&service->partial_started)<0) {
            lfgr_fail(&service->guardian,errno?errno:EIO,LFGR_S_WORKER);return;
        }
        service->partial_bytes+=(size_t)n;
        if (service->partial_bytes==sizeof(service->partial)) {
            struct lfg_message message;
            if (lfg_decode(&message,service->partial,sizeof(service->partial))!=LFG_OK)
                lfgr_fail(&service->guardian,EPROTO,LFGR_S_WORKER);
            else if(!service->guardian.sticky_error && service->native_bootstrap && message.kind==LFG_HELLO) {
                if(service->native_bootstrap(service->native_bootstrap_context,&message)<0)
                    lfgr_fail(&service->guardian,errno?errno:EPROTO,LFGR_S_READY);
            }
            else if (!service->guardian.sticky_error &&
                     !lfgr_worker_record(&service->guardian,&message))
                (void)lfbs_persist_current(service);
            service->partial_bytes=0;service->partial_started=0;++frames;
        }
    }
}
#ifndef LFBS_FINAL_CLOSE
#define LFBS_FINAL_CLOSE close
#endif
/* Separate from storage release: caller already obtained live RELEASED_CLEAN
 * and confirmed outer detach before RETIRE. Hold the verified executable until
 * this final boundary. Pre-finalization failure retains metadata/discovery;
 * attempted closes are never retried. A terminal reply requires native exit0.
 */
static inline int lfbs_finish_retire(struct lfbs_service *service) {
    struct lfgr_guardian *g=&service->guardian;
    errno=0;
    if (!g->released || !g->retired || g->sticky_error || !g->wait_valid ||
        !WIFEXITED(g->wait_status) || WEXITSTATUS(g->wait_status) ||
        g->custody_fd!=-1 || !service->channel_eof ||
        service->binding.native_fuse_fd!=-1 ||
        service->terminal_executable_fd<3 ||
        lfbs_status(&service->binding,g->status_fd,&g->identity)<0 ||
        lfbg_endpoint_check(&service->endpoint)<0 || lfbs_persist_current(service)<0) {
        lfgr_fail(g,errno?errno:EPROTO,LFGR_S_STATUS);return -1;
    }
    int error=0;
    int *fds[]={&service->progress_fd,&g->status_fd,&service->terminal_executable_fd};
    for(size_t i=0;i<sizeof(fds)/sizeof(fds[0]);++i) {
        int fd=*fds[i];*fds[i]=-1;
        if(LFBS_FINAL_CLOSE(fd)<0 && !error)error=errno?errno:EIO;
    }
    if(lfbg_endpoint_check(&service->endpoint)<0 ||
        unlinkat(service->endpoint.directory_fd,LFBG_SOCKET_NAME,0)<0 ||
        fsync(service->endpoint.directory_fd)<0) {
        if(!error)error=errno?errno:EIO;
    }
    int listener=service->endpoint.listener_fd,directory=service->endpoint.directory_fd;
    service->endpoint.listener_fd=service->endpoint.directory_fd=-1;
    service->endpoint.ready=0;
    if(LFBS_FINAL_CLOSE(listener)<0 && !error)error=errno?errno:EIO;
    if(LFBS_FINAL_CLOSE(directory)<0 && !error)error=errno?errno:EIO;
    service->terminal_done=1;service->terminal_error=error;
    if(error){lfgr_fail(g,error,LFGR_S_CLOSE);return -1;}
    return 0;
}

static inline void lfbs_rpc(struct lfbs_service *service) {
    int fd=lfbg_endpoint_accept(&service->endpoint);
    if (fd<0) {++service->public_refusals;return;}
    struct lfbg_stream peer;
    struct lfg_message request,reply;
    int64_t deadline;
    struct lfgr_guardian *g=&service->guardian;
    if (lfbg_deadline(service->rpc_ms,&deadline)<0 ||
        lfbg_public_receive_first(&peer,fd,service->public_uid,&request,deadline)!=1 ||
        lfbg_endpoint_check(&service->endpoint)<0 ||
        lfgr_reply(g,&request,&reply)<0) {
        ++service->public_refusals;goto done;
    }
    /* A normal OS unmount is the separate caller action. CLOSE never performs
     * it or tells an uninitialized worker that absent state has been proved. */
    if (request.kind==LFG_CLOSE && g->ready && !g->wait_valid && !g->sticky_error) {
        int absent=lfgr_check_absent(g);
        if (!absent && !service->close_started &&
            lfbg_now_ms(&service->close_started)<0)
            lfgr_fail(g,errno?errno:EIO,LFGR_S_NATIVE);
        if (lfgr_reply(g,&request,&reply)<0) {++service->public_refusals;goto done;}
    }
    if(request.kind==LFG_RETIRE && service->terminal_retire && reply.state==LFG_RETIRED) {
        (void)lfbs_finish_retire(service);
        if(lfgr_reply(g,&request,&reply)<0){++service->public_refusals;goto done;}
    }
    ++service->public_replies;
    if ((!service->terminal_done && lfbg_endpoint_check(&service->endpoint)<0) ||
        lfbg_send_until(&peer,&reply,deadline)<0) {
        ++service->public_send_errors;
        if(service->terminal_done)service->terminal_error=errno?errno:EIO;
    } else if(service->terminal_done && !service->terminal_error) {
        struct lfg_message ack;
        uint8_t wanted[LFG_FRAME_SIZE],actual[LFG_FRAME_SIZE];
        if(lfbg_receive_until(&peer,&ack,deadline)!=1)
            service->terminal_error=errno?errno:ECONNRESET;
        else if(lfg_encode(wanted,sizeof(wanted),&request)!=LFG_OK ||
            lfg_encode(actual,sizeof(actual),&ack)!=LFG_OK ||
            memcmp(wanted,actual,sizeof(wanted)))
            service->terminal_error=EPROTO;
    }
done:
    /* Public transport loss is not source/worker failure and never turns a live
     * completed state into unknown storage. A fresh bound nonce may reconnect. */
    if (close(fd)<0) {
        ++service->public_close_errors;
        if(service->terminal_done)service->terminal_error=errno?errno:EIO;
    }
}
static inline int lfbs_step(struct lfbs_service *service,unsigned wait_ms) {
    if (!service || !service->runtime_ready) {errno=EINVAL;return -1;}
    struct lfgr_guardian *g=&service->guardian;
    struct pollfd descriptors[2]={
        {.fd=service->channel_eof?-1:service->progress_fd,.events=POLLIN},
        {.fd=service->endpoint.listener_fd,.events=POLLIN}};
    int rc=poll(descriptors,2,(int)(wait_ms>100?100:wait_ms));
    if (rc<0 && errno!=EINTR) {lfgr_fail(g,errno?errno:EIO,LFGR_S_NATIVE);return -1;}
    lfbs_progress(service);
    if (service->channel_eof || g->sticky_error) (void)lfgr_reap(g,1);
    int64_t now;
    if (lfbg_now_ms(&now)<0) {lfgr_fail(g,errno?errno:EIO,LFGR_S_NATIVE);return -1;}
    if (!g->sticky_error &&
        ((!g->ready && now-service->started>=service->startup_ms) ||
         (service->partial_bytes && now-service->partial_started>=service->frame_ms) ||
         (service->close_started && !g->wait_valid &&
          now-service->close_started>=service->completion_ms)))
        lfgr_fail(g,ETIMEDOUT,LFGR_S_WORKER);
    if (!g->sticky_error && !g->released && g->wait_valid && g->drained)
        (void)lfgr_release(g);
    if (g->sticky_error && service->last_persisted_error!=g->sticky_error) {
        service->last_persisted_error=g->sticky_error;
        (void)lfbs_persist_current(service);
    }
    if (descriptors[1].revents&POLLIN) lfbs_rpc(service);
    return g->sticky_error?-1:0;
}

enum lfbs_begin_result { LFBS_NOT_TRANSFERRED=-1,LFBS_STARTED=0,LFBS_RETAINED=1 };
/* Native owner already used the reviewed pre-thread spawn primitive, owns this
 * exact blocked child, closed its own unused child-side channel, and verified
 * component_sha256 against the held executable used for that spawn. This is
 * an internal C composition boundary, not a public request/entry point.
 *
 * -1 transfers nothing: the caller STILL owns its already spawned child and
 * every supplied FD, and must preserve/reconcile them. 0 or1 transfers source,
 * status and parent progress FD to this service, setting caller slots to -1.
 * 1 withholds BIND and retains the owned child/source/status even when endpoint
 * publication or initial persistence failed. No automatic cleanup is provided.
 * The default entry accepts login-user REGULAR sources. The explicit provider
 * entry requires a root guardian and a nonroot worker already transitioned to
 * bind.uid. Root status/public RPC identity is separate from payload identity.
 */
static inline int lfbs_begin_owned(struct lfbs_service *service,
    const struct lfg_message *bind,pid_t child,int *source_fd,int *status_fd,
    int *progress_fd,const char *private_directory,const struct lfbs_native *native,int root_provider) {
    if (!service || !bind || !source_fd || !status_fd || !progress_fd ||
        !private_directory || !native || !native->ready || !native->absent ||
        getuid()!=geteuid() || getgid()!=getegid() || !bind->uid ||
        (root_provider ? getuid()!=0 : getuid()==0) ||
        *source_fd<3 || *status_fd<3 || *progress_fd<3 ||
        *source_fd==*status_fd || *source_fd==*progress_fd || *status_fd==*progress_fd ||
        !native->underlay_dev || !native->underlay_ino ||
        (bind->filesystem!=2 && bind->filesystem!=3) ||
        bind->source_kind!=(uint32_t)(root_provider?LFG_SOURCE_CHAR_PROVIDER:LFG_SOURCE_REGULAR) ||
        bind->native_id[0] || bind->native_id[1] ||
        bind->native_id[2]!=native->underlay_dev || bind->native_id[3]!=native->underlay_ino) {
        errno=EINVAL;return LFBS_NOT_TRANSFERRED;
    }
    memset(service,0,sizeof(*service));
    service->owned_child=child;service->progress_fd=-1;
    service->public_uid=getuid();
    service->binding.guardian_uid=getuid();service->binding.payload_uid=(uid_t)bind->uid;
    service->binding.root_provider=root_provider;
    service->binding.native_fuse_fd=-1;
    service->terminal_executable_fd=-1;
    service->guardian.custody_fd=service->guardian.status_fd=-1;
    service->endpoint.directory_fd=service->endpoint.listener_fd=-1;
    struct stat source,status;
    if (lfbs_source_metadata(&service->binding,*source_fd,&source)<0 ||
        lfbg_private_regular(*status_fd,&status)<0) return LFBS_NOT_TRANSFERRED;
    if (status.st_size || (!root_provider && source.st_size<=0) ||
        (source.st_ino==status.st_ino && source.st_dev==status.st_dev)) {
        errno=EINVAL;return LFBS_NOT_TRANSFERRED;
    }
    if (lfbg_process_capture(getpid(),&service->owner)<0 ||
        lfbg_process_capture(child,&service->worker)<0 ||
        lfbg_peer_current(&service->worker,LFBG_OWNED_PROGRESS)<0)
        return LFBS_NOT_TRANSFERRED;
    uint8_t boot[16];lfbg_process_boot_bytes(&service->owner,boot);
    if (bind->guardian_pid!=service->owner.pid ||
        bind->guardian_birth_sec!=service->owner.birth_sec ||
        bind->guardian_birth_usec!=service->owner.birth_usec ||
        bind->worker_pid!=service->worker.pid ||
        bind->worker_birth_sec!=service->worker.birth_sec ||
        bind->worker_birth_usec!=service->worker.birth_usec ||
        (!root_provider && bind->uid!=getuid()) || service->worker.real_uid!=bind->uid ||
        service->worker.effective_uid!=bind->uid || memcmp(bind->boot_id,boot,sizeof(boot))) {
        errno=ESTALE;return LFBS_NOT_TRANSFERRED;
    }
    service->binding.native=*native;
    if (lfbg_source_capture(*source_fd,&service->binding.source)<0 ||
        lfbg_status_capture(*status_fd,&service->binding.status)<0 ||
        lfbg_stream_init(&service->progress,*progress_fd,&service->worker,LFBG_OWNED_PROGRESS)<0)
        return LFBS_NOT_TRANSFERRED;
    for (unsigned i=0;i<3;++i) {
        int fd=i==0?*source_fd:i==1?*status_fd:*progress_fd;
        int flags=fcntl(fd,F_GETFD);
        if (flags<0 || fcntl(fd,F_SETFD,flags|FD_CLOEXEC)<0) return LFBS_NOT_TRANSFERRED;
    }
    if ((!root_provider && flock(*source_fd,LOCK_EX|LOCK_NB)<0) || flock(*status_fd,LOCK_EX|LOCK_NB)<0 ||
        lfgr_init(&service->guardian,bind,child,*source_fd,*status_fd,&lfbs_ops,&service->binding)<0)
        return LFBS_NOT_TRANSFERRED;
    service->progress_fd=*progress_fd;
    *source_fd=*status_fd=*progress_fd=-1;
    service->runtime_ready=1;
    service->startup_ms=30000;service->frame_ms=5000;
    service->completion_ms=120000;service->rpc_ms=2000;
    if (lfbg_now_ms(&service->started)<0 ||
        lfbg_endpoint_create(private_directory,&service->endpoint)!=0) {
        service->launch_error=errno?errno:EIO;
        lfgr_fail(&service->guardian,service->launch_error,LFGR_S_NATIVE);
    }
    if (lfbs_persist_current(service)<0) service->launch_error=errno?errno:EIO;
    /* As in the Mac launch composition, no BIND may authorize setup after a
     * known status/endpoint error. The blocked worker's bounded receive ends
     * without initializing any writable backend; ownership remains retained. */
    int64_t deadline;
    if (!service->launch_error &&
        (lfbg_deadline(5000,&deadline)<0 ||
         lfbg_send_until(&service->progress,bind,deadline)<0)) {
        service->launch_error=errno?errno:EIO;
        lfgr_fail(&service->guardian,service->launch_error,LFGR_S_WORKER);
    }
    return service->launch_error?LFBS_RETAINED:LFBS_STARTED;
}
static inline int lfbs_begin(struct lfbs_service *service,
    const struct lfg_message *bind,pid_t child,int *source_fd,int *status_fd,
    int *progress_fd,const char *private_directory,const struct lfbs_native *native) {
    return lfbs_begin_owned(service,bind,child,source_fd,status_fd,progress_fd,private_directory,native,0);
}
static inline int lfbs_begin_provider(struct lfbs_service *service,
    const struct lfg_message *bind,pid_t child,int *source_fd,int *status_fd,
    int *progress_fd,const char *private_directory,const struct lfbs_native *native) {
    return lfbs_begin_owned(service,bind,child,source_fd,status_fd,progress_fd,private_directory,native,1);
}
/* Default RETIRED stays live/replayable. A verified native bootstrap can opt
 * into terminal_retire while transferring its held executable descriptor.
 * It must exit with terminal_error?1:0 ONLY after terminal_done; all earlier
 * errors retain custody and the service. No standalone launch/discovery is
 * supplied here. Missing guardian/file data never mean storage completion.
 */
#endif
