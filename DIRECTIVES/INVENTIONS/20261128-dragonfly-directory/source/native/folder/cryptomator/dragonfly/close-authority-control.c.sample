/* Real pipe/thread close-state controls with dummy authority, no mount or key. */
#include "managed.c"
#include <poll.h>
#define CHECK(c) do {if(!(c)){fprintf(stderr,"authority check failed line %d errno %d\n",__LINE__,errno);exit(1);}}while(0)
struct control {
    struct channel_state state;
    pthread_t thread;
    int writer,reader;
};
static void setup(struct control *c) {
    memset(c,0,sizeof(*c));
    int authority[2],replies[2];CHECK(pipe(authority)==0 && pipe(replies)==0);
    int input=fcntl(authority[0],F_DUPFD_CLOEXEC,16),output=fcntl(replies[1],F_DUPFD_CLOEXEC,16);
    c->writer=fcntl(authority[1],F_DUPFD_CLOEXEC,16);c->reader=fcntl(replies[0],F_DUPFD_CLOEXEC,16);
    CHECK(input>=16 && output>=16 && c->writer>=16 && c->reader>=16);
    close(authority[0]);close(authority[1]);close(replies[0]);close(replies[1]);
    CHECK(dup2(input,7)==7 && dup2(output,5)==5);close(input);close(output);
    CHECK(readable_fifo(7));
    CHECK(pthread_create(&c->thread,NULL,authority_reader,&c->state)==0);
}
static void send_token(struct control *c,const char *token) {CHECK(write(c->writer,token,6)==6);}
static void expect(struct control *c,const char *token) {
    struct pollfd wait={c->reader,POLLIN,0};CHECK(poll(&wait,1,1000)==1);
    char value[6];CHECK(read(c->reader,value,6)==6 && !memcmp(value,token,6));
}
static void ended(struct control *c,int error) {
    atomic_store(&c->state.terminal_error,error);atomic_store(&c->state.loop_ended,1);
}
static void finish(struct control *c,int allowed) {
    CHECK(pthread_join(c->thread,NULL)==0);
    CHECK(can_dispose(&c->state,0)==allowed);
    if(!allowed) {struct pollfd wait={c->reader,POLLIN,0};CHECK(poll(&wait,1,50)==0);}
    if(c->writer>=0) close(c->writer);
    close(c->reader);close(5);close(7);
}
int main(void) {
    CHECK(getuid()!=0 && geteuid()==getuid() && signal(SIGPIPE,SIG_IGN)!=SIG_ERR);
    struct control c;
    setup(&c);
    int native_access_mode=fcntl(7,F_GETFL)&O_ACCMODE;
    CHECK(!can_dispose(&c.state,0));
    send_token(&c,"LDFB1\n");expect(&c,"LDFB1\n");CHECK(atomic_load(&c.state.prepared)==1);
    send_token(&c,"LDFR1\n");expect(&c,"LDFR1\n");CHECK(atomic_load(&c.state.prepared)==0);
    send_token(&c,"LDFB1\n");expect(&c,"LDFB1\n");ended(&c,ENOTCONN);
    CHECK(!can_dispose(&c.state,0));send_token(&c,"LDFU1\n");finish(&c,1);
    // Errors beyond documented native endpoint end remain sticky, despite an
    // otherwise correctly ordered authority exchange.
    setup(&c);send_token(&c,"LDFB1\n");expect(&c,"LDFB1\n");ended(&c,EIO);
    send_token(&c,"LDFU1\n");finish(&c,0);
    setup(&c);send_token(&c,"LDFB1\n");expect(&c,"LDFB1\n");ended(&c,0);
    close(c.writer);c.writer=-1;finish(&c,0);
    setup(&c);ended(&c,0);close(c.writer);c.writer=-1;finish(&c,0);
    setup(&c);ended(&c,ENOTCONN);send_token(&c,"LDFB1\n");finish(&c,0);
    setup(&c);send_token(&c,"LDFB1\n");expect(&c,"LDFB1\n");send_token(&c,"LDFB1\n");finish(&c,0);
    setup(&c);send_token(&c,"LDFR1\n");finish(&c,0);
    setup(&c);send_token(&c,"BAD001");finish(&c,0);
    setup(&c);send_token(&c,"LDFU1\n");finish(&c,0);
    setup(&c);send_token(&c,"LDFB1\n");expect(&c,"LDFB1\n");ended(&c,0);
    send_token(&c,"LDFU1\n");finish(&c,0);
    printf("{\"uid\":%u,\"euid\":%u,\"native_authority_access_mode\":%d,\"cases_passed\":10,\"cases_failed\":0,"
           "\"busy_cancel_reprepare_commit\":true,\"no_disposal_before_commit\":true,"
           "\"unexpected_error_sticky\":true,\"missing_commit_refused\":true,\"authority_eof_refused\":true,"
           "\"early_channel_end_refused\":true,\"duplicate_begin_refused\":true,\"cancel_without_begin_refused\":true,"
           "\"bad_token_refused\":true,\"commit_without_begin_refused\":true}\n",getuid(),geteuid(),native_access_mode);
    return 0;
}
