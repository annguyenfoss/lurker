//go:build dragonfly

// These tests exercise native syscalls and marshalling without opening FUSE.
package dragonflycheck

import (
	"bytes"
	"context"
	"encoding/binary"
	"encoding/json"
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"syscall"
	"testing"
	"time"
	"unsafe"

	"github.com/hanwen/go-fuse/v2/fs"
	"github.com/hanwen/go-fuse/v2/fuse"
	sc "github.com/rfjakob/gocryptfs/v2/internal/syscallcompat"
	"golang.org/x/sys/unix"
)

func TestNativeReadlinkAndTimes(t *testing.T) {
	dir := t.TempDir()
	f, err := os.Create(filepath.Join(dir, "file"))
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	if err = os.Symlink("file", filepath.Join(dir, "link")); err != nil {
		t.Fatal(err)
	}
	d, err := os.Open(dir)
	if err != nil {
		t.Fatal(err)
	}
	defer d.Close()
	if target, err := sc.Readlinkat(int(d.Fd()), "link"); err != nil || target != "file" {
		t.Fatalf("readlinkat: %q %v", target, err)
	}
	if _, err := sc.Readlinkat(int(d.Fd()), "missing"); err != unix.ENOENT {
		t.Fatalf("missing: %v", err)
	}
	a, m := time.Unix(1700000001, 123456789), time.Unix(1700000002, 987654321)
	if err := sc.FutimesNano(int(f.Fd()), &a, &m); err != nil {
		t.Fatal(err)
	}
	var st unix.Stat_t
	if err := unix.Fstat(int(f.Fd()), &st); err != nil {
		t.Fatal(err)
	}
	// Compare against native libc on the same backing filesystem. HAMMER2 can
	// expose a shared atime/mtime and microsecond precision; do not mistake that
	// for Go marshalling, or claim distinct nanosecond preservation there.
	output, err := exec.Command(os.Getenv("DF_TIME_CONTROL"), filepath.Join(dir, "native-control")).Output()
	if err != nil {
		t.Fatal(err)
	}
	var native [4]int64
	if err := json.Unmarshal(output, &native); err != nil {
		t.Fatal(err)
	}
	t.Logf("native libc timestamps: %v", native)
	if observed := [4]int64{st.Atim.Sec, st.Atim.Nsec, st.Mtim.Sec, st.Mtim.Nsec}; observed != native {
		t.Fatalf("Go timestamps %v differ from native libc %v", observed, native)
	}
	if err := sc.FutimesNano(int(f.Fd()), nil, nil); err != nil {
		t.Fatal(err)
	}
	converted, err := sc.Fstatat2(int(d.Fd()), "file", unix.AT_SYMLINK_NOFOLLOW)
	if err != nil || converted.Atim != syscall.Timespec(st.Atim) || converted.Mtim != syscall.Timespec(st.Mtim) ||
		converted.Ino != st.Ino || converted.Uid != st.Uid || converted.Blksize != uint32(st.Blksize) {
		t.Fatalf("stat conversion/UTIME_OMIT: %+v %v", converted, err)
	}
}

func TestNativeDirectoryCookies(t *testing.T) {
	dir := t.TempDir()
	for _, name := range []string{"one", "two", "three"} {
		if err := os.WriteFile(filepath.Join(dir, name), []byte(name), 0600); err != nil {
			t.Fatal(err)
		}
	}
	stream, errno := fs.NewLoopbackDirStream(dir)
	if errno != 0 {
		t.Fatal(errno)
	}
	defer stream.Close()
	var entries []fuse.DirEntry
	for stream.HasNext() {
		e, errno := stream.Next()
		if errno != 0 {
			t.Fatal(errno)
		}
		entries = append(entries, e)
	}
	if len(entries) != 3 {
		t.Fatalf("entries: %+v", entries)
	}
	seeker := stream.(fs.FileSeekdirer)
	for i, expected := range entries {
		if errno := seeker.Seekdir(context.Background(), uint64(i)); errno != 0 {
			t.Fatal(errno)
		}
		got, errno := stream.Next()
		if errno != 0 || got != expected || got.Off != uint64(i+1) {
			t.Fatalf("cookie %d: %+v %v", i, got, errno)
		}
	}
	if errno := seeker.Seekdir(context.Background(), ^uint64(0)); errno != syscall.EINVAL {
		t.Fatal(errno)
	}
	if errno := stream.(fs.FileFsyncdirer).Fsyncdir(context.Background(), 0); errno != 0 {
		t.Fatal(errno)
	}
	stream.Close()
	if _, errno := stream.Next(); errno != syscall.EBADF {
		t.Fatal(errno)
	}
}

func TestNativeDirentBoundsAndWireSizes(t *testing.T) {
	for _, size := range []int{0, 1, 8, 15, 16, 23} {
		var d fuse.DirEntry
		if d.Parse(make([]byte, size)) != 0 {
			t.Fatalf("accepted short record: %d", size)
		}
	}
	buf := make([]byte, 24)
	binary.LittleEndian.PutUint64(buf, 123)
	binary.LittleEndian.PutUint16(buf[8:], 3)
	buf[10] = syscall.DT_REG
	copy(buf[16:], "abc")
	var d fuse.DirEntry
	if n := d.Parse(buf); n != 24 || d.Name != "abc" || d.Ino != 123 || d.Mode != syscall.S_IFREG {
		t.Fatalf("dirent: %d %+v", n, d)
	}
	binary.LittleEndian.PutUint16(buf[8:], 256)
	if d.Parse(buf) != 0 {
		t.Fatal("accepted oversized name")
	}
	if unsafe.Sizeof(fuse.InitOut{}) != 64 || unsafe.Sizeof(fuse.Attr{}) != 88 ||
		unsafe.Sizeof(fuse.EntryOut{}) != 128 || unsafe.Sizeof(fuse.AttrOut{}) != 104 {
		t.Fatal("wire sizes differ from frozen native C ABI")
	}
}

func TestUnsupportedOperationsRemainErrors(t *testing.T) {
	dir := t.TempDir()
	if _, err := sc.Lgetxattr(dir, "user.test"); err != unix.EOPNOTSUPP {
		t.Fatal(err)
	}
	if _, err := sc.Llistxattr(dir); err != unix.EOPNOTSUPP {
		t.Fatal(err)
	}
	if err := sc.Renameat2(-1, "one", -1, "two", sc.RENAME_NOREPLACE); err != unix.EOPNOTSUPP {
		t.Fatal(err)
	}
	if err := sc.Fallocate(-1, 0, 0, 4096); err != unix.EOPNOTSUPP {
		t.Fatal(err)
	}
}

func TestNativeInitProtocol(t *testing.T) {
	for _, unique := range []uint64{0, 1234} {
		// Native fuse_init_in has only four uint32 fields after its 40-byte header.
		// Exercise the real request parser and INIT reply with no FUSE descriptor.
		in := make([]byte, 56)
		binary.LittleEndian.PutUint32(in[0:], uint32(len(in)))
		binary.LittleEndian.PutUint32(in[4:], 26) // FUSE_INIT in frozen native header.
		binary.LittleEndian.PutUint64(in[8:], unique)
		binary.LittleEndian.PutUint32(in[40:], 7)
		binary.LittleEndian.PutUint32(in[44:], 28)
		binary.LittleEndian.PutUint32(in[48:], 128*1024)
		flags := uint32(fuse.CAP_ASYNC_READ | fuse.CAP_BIG_WRITES)
		binary.LittleEndian.PutUint32(in[52:], flags)
		out := make([]byte, 80) // Native 16-byte reply header + 64-byte INIT.
		server := fuse.NewProtocolServer(fuse.NewDefaultRawFileSystem(), &fuse.MountOptions{})
		n, status := server.HandleRequest([][]byte{in}, [][]byte{out})
		if status != fuse.OK || n != 80 || binary.LittleEndian.Uint32(out) != 80 ||
			binary.LittleEndian.Uint32(out[4:]) != 0 || binary.LittleEndian.Uint64(out[8:]) != unique {
			t.Fatalf("INIT header: n=%d status=%v bytes=%x", n, status, out)
		}
		if binary.LittleEndian.Uint32(out[16:]) != 7 || binary.LittleEndian.Uint32(out[20:]) != 28 ||
			binary.LittleEndian.Uint32(out[28:]) & ^flags != 0 {
			t.Fatalf("INIT version/flags: %x", out[16:])
		}
		for _, b := range out[48:] { // Native unused[8], not newer Linux fields.
			if b != 0 {
				t.Fatalf("nonzero native INIT reserved bytes: %x", out[48:])
			}
		}
	}
}

type nativeWriteCapture struct {
	fuse.RawFileSystem
	vectored bool
	data     []byte
	calls    int
}

func (c *nativeWriteCapture) Writev(_ context.Context, _ *fuse.WriteIn, data [][]byte) (uint32, fuse.Status) {
	if !c.vectored {
		return 0, fuse.ENOSYS
	}
	c.calls++
	for _, part := range data {
		c.data = append(c.data, part...)
	}
	return uint32(len(c.data)), fuse.OK
}

func (c *nativeWriteCapture) Write(_ context.Context, _ *fuse.WriteIn, data []byte) (uint32, fuse.Status) {
	c.calls++
	c.data = append(c.data, data...)
	return uint32(len(c.data)), fuse.OK
}

func TestNativePaddedWriteProtocol(t *testing.T) {
	for _, vectored := range []bool{false, true} {
		for _, split := range []bool{false, true} {
			for _, declared := range []int{1674, 4097} {
				// Stock DragonFly's buffer callback allocates a full page in
				// the packet but sets fuse_write_in.size to actual EOF bytes.
				in := make([]byte, 80+4096)
				binary.LittleEndian.PutUint32(in[0:], uint32(len(in)))
				binary.LittleEndian.PutUint32(in[4:], 16) // FUSE_WRITE
				binary.LittleEndian.PutUint64(in[8:], 99)
				binary.LittleEndian.PutUint64(in[16:], 1)
				binary.LittleEndian.PutUint64(in[40:], 9)
				binary.LittleEndian.PutUint32(in[56:], uint32(declared))
				copy(in[80:], bytes.Repeat([]byte{0x43}, 1674))
				iov := [][]byte{in}
				if split {
					iov = [][]byte{in[:80+1000], in[80+1000:]}
				}
				capture := &nativeWriteCapture{RawFileSystem: fuse.NewDefaultRawFileSystem(), vectored: vectored}
				server := fuse.NewProtocolServer(capture, &fuse.MountOptions{})
				out := make([]byte, 24)
				n, status := server.HandleRequest(iov, [][]byte{out})
				if status != fuse.OK {
					t.Fatalf("transport: %v", status)
				}
				if declared > 4096 {
					if n != 16 || int32(binary.LittleEndian.Uint32(out[4:])) != -int32(fuse.EIO) || capture.calls != 0 {
						t.Fatalf("short WRITE accepted: %x calls=%d", out, capture.calls)
					}
				} else if n != 24 || binary.LittleEndian.Uint32(out[16:]) != uint32(declared) ||
					capture.calls != 1 || !bytes.Equal(capture.data, in[80:80+declared]) {
					t.Fatalf("transport padding became file data: vectored=%v split=%v captured=%d declared=%d n=%d out=%x",
						vectored, split, len(capture.data), declared, n, out)
				}
			}
		}
	}
}

type nativeWriteFailure struct {
	fuse.RawFileSystem
	vectored bool
	status   fuse.Status
}

func (f *nativeWriteFailure) Writev(context.Context, *fuse.WriteIn, [][]byte) (uint32, fuse.Status) {
	if !f.vectored {
		return 0, fuse.ENOSYS
	}
	return 0, f.status
}

func (f *nativeWriteFailure) Write(context.Context, *fuse.WriteIn, []byte) (uint32, fuse.Status) {
	return 0, f.status
}

func TestNativeWriteErrorProtocol(t *testing.T) {
	// Exercise actual request parsing, dispatch and reply serialization. An
	// engine write failure must carry a native errno and no successful byte count.
	// This proves the userspace boundary only, not kernel buffered-I/O reporting.
	for _, vectored := range []bool{false, true} {
		for _, errno := range []syscall.Errno{syscall.EIO, syscall.ENOSPC, syscall.EOPNOTSUPP} {
			in := make([]byte, 80+4096)
			binary.LittleEndian.PutUint32(in, uint32(len(in)))
			binary.LittleEndian.PutUint32(in[4:], 16) // Native FUSE_WRITE.
			binary.LittleEndian.PutUint64(in[8:], 123)
			binary.LittleEndian.PutUint64(in[16:], 1)
			binary.LittleEndian.PutUint32(in[56:], 4096)
			failure := &nativeWriteFailure{RawFileSystem: fuse.NewDefaultRawFileSystem(),
				vectored: vectored, status: fuse.Status(errno)}
			server := fuse.NewProtocolServer(failure, &fuse.MountOptions{})
			out := make([]byte, 24)
			n, status := server.HandleRequest([][]byte{in}, [][]byte{out})
			if status != fuse.OK || n != 16 || binary.LittleEndian.Uint32(out) != 16 ||
				int32(binary.LittleEndian.Uint32(out[4:])) != -int32(errno) ||
				binary.LittleEndian.Uint64(out[8:]) != 123 {
				t.Fatalf("write error lost: vectored=%v errno=%v n=%d status=%v reply=%x",
					vectored, errno, n, status, out)
			}
		}
	}
}

func TestNativeTransportRefusesOrdinaryMountsAndUnrelatedDescriptors(t *testing.T) {
	file, err := os.Open(os.DevNull)
	if err != nil {
		t.Fatal(err)
	}
	defer file.Close()
	for _, target := range []string{t.TempDir(), "/dev/fd/0", "/dev/fd/999999", "/dev/fd/" + fmt.Sprint(file.Fd())} {
		if server, err := fuse.NewServer(fuse.NewDefaultRawFileSystem(), target, &fuse.MountOptions{}); err == nil {
			t.Fatalf("unqualified descriptor/path accepted: %s server=%v", target, server)
		}
	}
}

// DragonFly's FUSE statvfs reports PAGE_SIZE fragments regardless of the
// backing filesystem's block size. Preserve byte counts across that conversion.
func TestNativeStatfsPageUnits(t *testing.T) {
	page := uint64(os.Getpagesize())
	for _, size := range []int64{512, 2048, 4096, 16384, 65536} {
		st := syscall.Statfs_t{Bsize: size, Blocks: 10003, Bfree: 9001, Bavail: 8001, Files: 73, Ffree: 29}
		var out fuse.StatfsOut
		out.FromStatfsT(&st)
		if uint64(out.Bsize) != page || uint64(out.Frsize) != page || out.Files != 73 || out.Ffree != 29 {
			t.Fatalf("wrong fragment/file units for block size %d: %+v", size, out)
		}
		for _, pair := range [][2]uint64{{out.Blocks, uint64(st.Blocks)}, {out.Bfree, uint64(st.Bfree)}, {out.Bavail, uint64(st.Bavail)}} {
			actual, wanted := pair[0]*page, pair[1]*uint64(size)
			if actual > wanted || wanted-actual >= page {
				t.Fatalf("block size %d: encoded bytes %d differ from source %d", size, actual, wanted)
			}
		}
	}
	var out fuse.StatfsOut
	out.FromStatfsT(&syscall.Statfs_t{Bsize: 4096, Blocks: -1, Bfree: -1, Bavail: -1})
	if out.Blocks != 0 || out.Bfree != 0 || out.Bavail != 0 {
		t.Fatalf("negative counts became available storage: %+v", out)
	}
	out.FromStatfsT(&syscall.Statfs_t{Bsize: 65536, Blocks: 1<<63 - 1})
	if out.Blocks != ^uint64(0) {
		t.Fatalf("unrepresentable fragment count wrapped: %d", out.Blocks)
	}
}
