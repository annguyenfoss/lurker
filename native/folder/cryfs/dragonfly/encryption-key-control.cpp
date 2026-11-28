/* Actual pinned CryFS EncryptionKey/Data classes with dummy bytes only. */
#include "locked-arena.h"
#include <cpp-utils/crypto/symmetric/EncryptionKey.h>
#include <sys/resource.h>
#include <cerrno>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <grp.h>
#include <memory>
#include <unistd.h>
#include <vector>

#define CHECK(condition) do { if (!(condition)) { std::fprintf(stderr, "key control failed at line %d errno %d\n", __LINE__, errno); std::exit(1); } } while (0)

static bool zero(const void *data) {
    const auto *bytes = static_cast<const unsigned char *>(data);
    for (size_t i=0; i<DF_KEY_SLOT_BYTES; i++) if (bytes[i]) return false;
    return true;
}

int main() {
    using cpputils::EncryptionKey;
    CHECK(getuid() == 0 && geteuid() == 0);
    CHECK(std::getenv("SUDO_UID") && !std::strcmp(std::getenv("SUDO_UID"), "1300"));
    CHECK(std::getenv("SUDO_GID") && !std::strcmp(std::getenv("SUDO_GID"), "1300"));
    struct rlimit limit = {0,0}; CHECK(setrlimit(RLIMIT_CORE, &limit) == 0);
    CHECK(df_key_arena_init() == 0);
    gid_t group = 1300;
    CHECK(setgroups(1,&group) == 0 && setresgid(group,group,group) == 0 && setresuid(1300,1300,1300) == 0);
    CHECK(df_key_arena_caller(1300,1300) == 0);
    errno=0; CHECK(setuid(0) == -1 && errno == EPERM);
    const void *released;
    std::unique_ptr<EncryptionKey> copy;
    {
        auto key = EncryptionKey::FromString("A55A0102030405060708090A0B0C0D0E");
        CHECK(key.binaryLength() == 16 && key.ToString() == "A55A0102030405060708090A0B0C0D0E");
        released = key.data();
        copy.reset(new EncryptionKey(key));
        CHECK(copy->data() == key.data());
        auto first = key.take(5);
        auto rest = key.drop(5);
        CHECK(first.ToString() == "A55A010203" && rest.ToString() == "0405060708090A0B0C0D0E");
        CHECK(first.data() != key.data() && rest.data() != key.data());
        CHECK(df_key_arena_close() == -1 && errno == EBUSY);
    }
    CHECK(copy->ToString() == "A55A0102030405060708090A0B0C0D0E");
    CHECK(df_key_arena_close() == -1 && errno == EBUSY);
    copy.reset();
    CHECK(zero(released));
    {
        auto key = EncryptionKey::Null(32);
        CHECK(key.binaryLength() == 32 && zero(key.data()));
    }
    {
        std::vector<EncryptionKey> keys;
        keys.reserve(DF_KEY_SLOTS);
        for (int i=0; i<DF_KEY_SLOTS; i++) keys.push_back(EncryptionKey::FromString("A5"));
        bool refused=false;
        try { (void)EncryptionKey::Null(32); }
        catch (const std::runtime_error &) { refused = errno == ENOMEM; }
        CHECK(refused);
    }
    // Destruction of all actual upstream key owners must release every slot.
    CHECK(df_key_arena_close() == 0);
    std::printf("{\"uid\":%u,\"euid\":%u,\"gid\":%u,\"egid\":%u,"
                "\"upstream_key_decode_encode\":true,\"copy_shared_lifetime\":true,"
                "\"take_drop\":true,\"wipe_after_last_owner\":true,"
                "\"actual_key_exhaustion\":true,\"all_keys_released_before_unmap\":true}\n",
                getuid(),geteuid(),getgid(),getegid());
}
