/* Actual pinned OnDiskBlockStore2 implementations, dummy bytes, caller only. */
#include <blockstore/implementations/ondisk/OnDiskBlockStore2.h>
#include <boost/filesystem.hpp>
#include <cerrno>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fcntl.h>
#include <string>
#include <system_error>
#include <unistd.h>

#define CHECK(c) do { if (!(c)) { std::fprintf(stderr,"blockstore control failed line %d errno %d\n",__LINE__,errno);std::exit(1); } } while(0)
static long write_budget=-1;
extern "C" ssize_t __real_write(int,const void*,size_t);
extern "C" ssize_t __wrap_write(int fd,const void *data,size_t bytes) {
    if(write_budget==0) {errno=EIO;return -1;}
    if(write_budget>0 && bytes>static_cast<size_t>(write_budget)) bytes=write_budget;
    ssize_t count=__real_write(fd,data,bytes);
    if(write_budget>0 && count>0) write_budget-=count;
    return count;
}

static std::string read_fd(int fd) {
    char bytes[20000];ssize_t count=pread(fd,bytes,sizeof(bytes),0);CHECK(count>=0);
    return std::string(bytes,static_cast<size_t>(count));
}

int main(int argc,char **argv) {
    CHECK(argc==3 && getuid()!=0 && geteuid()==getuid());
    const std::string variant=argv[2];
    CHECK(variant=="upstream" || variant=="durable" || variant=="exclusive");
    boost::filesystem::path root(argv[1]);
    CHECK(boost::filesystem::create_directory(root));
    blockstore::ondisk::OnDiskBlockStore2 store(root);
    const auto id=blockstore::BlockId::FromString("00000000000000000000000000000001");
    const auto other=blockstore::BlockId::FromString("00000000000000000000000000000002");
    cpputils::Data original(16384),updated(16384);
    std::memset(original.data(),0x31,original.size());std::memset(updated.data(),0x62,updated.size());
    CHECK(store.tryCreate(id,original));
    auto loaded=store.load(id);
    const bool present=loaded && *loaded==original;
    std::printf("{\"event\":\"new_block_read\",\"variant\":\"%s\",\"loaded\":%s}\n",variant.c_str(),present?"true":"false");std::fflush(stdout);
    if(!present) return 42;
    CHECK(!store.tryCreate(id,updated));loaded=store.load(id);CHECK(loaded && *loaded==original);
    const auto name=id.ToString(),othername=other.ToString();
    const auto path=root/name.substr(0,3)/name.substr(3);
    if(variant=="upstream") {
        store.store(id,updated);loaded=store.load(id);CHECK(loaded && *loaded==updated);
    } else {
        int held=open(path.c_str(),O_RDONLY|O_NOFOLLOW);CHECK(held>=0);
        const auto before=read_fd(held);
        store.store(id,updated);loaded=store.load(id);CHECK(loaded && *loaded==updated);
        CHECK(read_fd(held)==before);close(held);
        // Inject a short write followed by EIO in this real translation unit.
        // Previously committed bytes must survive; partial new IDs must vanish.
        bool failed=false;write_budget=1024;
        try {store.store(id,original);}catch(const std::system_error &error) {failed=error.code().value()==EIO;}
        write_budget=-1;CHECK(failed);loaded=store.load(id);CHECK(loaded && *loaded==updated);
        failed=false;write_budget=1024;
        try {(void)store.tryCreate(other,original);}catch(const std::system_error &error) {failed=error.code().value()==EIO;}
        write_budget=-1;CHECK(failed && !store.load(other));
        CHECK(!boost::filesystem::exists(root/othername.substr(0,3)/othername.substr(3)));
    }
    CHECK(store.remove(id) && !store.load(id) && store.numBlocks()==0);
    std::printf("{\"status\":\"passed-actual-blockstore-control\",\"variant\":\"%s\",\"uid\":%u,\"new_read\":true,\"existing_no_clobber\":true,\"replacement_read\":true,\"remove\":true,\"fault_injection\":%s}\n",variant.c_str(),getuid(),variant=="upstream"?"false":"true");
}
