/* AGPL-3.0-only. Native directory handles for the public CryptoFS path mapping. */
package org.cryptomator.frontend.fuse.mount;

import org.cryptomator.cryptofs.CryptoFileSystem;
import org.cryptomator.frontend.fuse.FileNameTranscoder;
import org.cryptomator.jfuse.api.Errno;
import org.cryptomator.jfuse.api.FileInfo;
import java.io.IOException;
import java.nio.channels.FileChannel;
import java.nio.file.*;
import java.util.HashMap;
import java.util.Map;

final class DragonFlyDirectorySync {
    private final Path root;
    private final Errno errno;
    private final Map<Long,FileChannel> channels=new HashMap<>();
    private long nextHandle=1;

    DragonFlyDirectorySync(Path root,Errno errno) { this.root=root;this.errno=errno; }

    synchronized int open(String path,FileInfo info) {
        try {
            if (!(root.getFileSystem() instanceof CryptoFileSystem crypto)) return -errno.enotsup();
            if (path==null || !path.startsWith("/")) return -errno.einval();
            Path cleartext=root.resolve(FileNameTranscoder.transcoder().fuseToNio(path.substring(1))).normalize();
            if (!cleartext.startsWith(root) || !Files.isDirectory(cleartext,LinkOption.NOFOLLOW_LINKS)) return -errno.enotdir();
            // CryptoFS 2.8's public API returns the actual data directory,
            // rather than the encrypted directory-ID entry in its parent.
            Path ciphertext=crypto.getCiphertextPath(cleartext);
            if (!Files.isDirectory(ciphertext,LinkOption.NOFOLLOW_LINKS)) return -errno.enotdir();
            FileChannel held=FileChannel.open(ciphertext,StandardOpenOption.READ,LinkOption.NOFOLLOW_LINKS);
            long handle=nextHandle++;
            if (handle<=0) { held.close();return -errno.eio(); }
            channels.put(handle,held);info.setFh(handle);
            return 0;
        } catch (NoSuchFileException error) { return -errno.enoent(); }
        catch (AccessDeniedException error) { return -errno.eacces(); }
        catch (IOException | RuntimeException error) { return -errno.eio(); }
    }

    synchronized int sync(FileInfo info) {
        FileChannel held=channels.get(info.getFh());
        if (held==null) return -errno.ebadf();
        try {
            // Use the held native directory, including after a cleartext rename.
            // Metadata is always included even for DragonFly's datasync request.
            held.force(true);
            return 0;
        } catch (IOException | RuntimeException error) { return -errno.eio(); }
    }

    synchronized int release(FileInfo info) {
        FileChannel held=channels.get(info.getFh());
        if (held==null) return -errno.ebadf();
        try { held.close();channels.remove(info.getFh());return 0; }
        catch (IOException | RuntimeException error) { return -errno.eio(); }
    }

    synchronized void requireReleased() throws IOException {
        if (!channels.isEmpty()) throw new IOException("Native directory handles remain; retain CryptoFS");
    }
}
