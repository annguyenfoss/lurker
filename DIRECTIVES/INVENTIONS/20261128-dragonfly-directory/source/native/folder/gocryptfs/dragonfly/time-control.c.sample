/* Equivalent native libc control for backing-filesystem timestamp semantics. */
#include <sys/stat.h>
#include <fcntl.h>
#include <stdio.h>
#include <unistd.h>

int main(int argc, char **argv)
{
    struct timespec ts[2] = {{1700000001, 123456789}, {1700000002, 987654321}};
    struct stat st;
    int fd;
    if (argc != 2 || getuid() == 0 || getuid() != geteuid()) return 77;
    fd = open(argv[1], O_RDWR | O_CREAT | O_EXCL | O_NOFOLLOW, 0600);
    if (fd == -1) { perror("open"); return 1; }
    if (futimens(fd, ts) || fstat(fd, &st)) { perror("futimens/fstat"); return 1; }
    printf("[%lld,%ld,%lld,%ld]\n", (long long)st.st_atim.tv_sec, st.st_atim.tv_nsec,
           (long long)st.st_mtim.tv_sec, st.st_mtim.tv_nsec);
    if (close(fd) || unlink(argv[1])) { perror("close/unlink"); return 1; }
    return 0;
}
