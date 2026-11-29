/* AGPL-3.0-only. Defer upstream destructive cleanup to the proved close owner.
 * All data/permission/fsync operations remain ordinary upstream delegation. */
package org.cryptomator.frontend.fuse.mount;

import org.cryptomator.frontend.fuse.FuseNioAdapter;
import org.cryptomator.jfuse.api.FuseOperations;
import org.cryptomator.jfuse.api.FuseOperationsDecorator;
import org.cryptomator.jfuse.api.Errno;
import org.cryptomator.jfuse.api.FileInfo;
import java.io.IOException;
import java.nio.file.Path;
import java.util.EnumSet;
import java.util.Set;
import java.util.concurrent.atomic.AtomicInteger;

final class DragonFlyDeferredAdapter implements FuseNioAdapter,FuseOperationsDecorator {
    private final FuseNioAdapter delegate;
    private final DragonFlyDirectorySync directories;
    private final AtomicInteger destroys=new AtomicInteger();
    private boolean attempted,closed;
    private Throwable failure;
    DragonFlyDeferredAdapter(FuseNioAdapter delegate,Path root,Errno errno) {
        this.delegate=java.util.Objects.requireNonNull(delegate);
        this.directories=new DragonFlyDirectorySync(root,errno);
    }
    public FuseOperations delegate() { return delegate; }
    @Override public Set<Operation> supportedOperations() {
        var operations=EnumSet.copyOf(delegate.supportedOperations());
        operations.add(Operation.FSYNCDIR);
        return operations;
    }
    @Override public int opendir(String path,FileInfo info) { return directories.open(path,info); }
    @Override public int fsyncdir(String path,int datasync,FileInfo info) { return directories.sync(info); }
    @Override public int releasedir(String path,FileInfo info) { return directories.release(info); }
    public boolean isInUse() { return delegate.isInUse(); }
    /** DESTROY is a void protocol notification. Upstream closes the adapter and
     * swallows its errors here, before the parent has its normal-unmount0
     * receipt. Record it; the builder performs actual close once after proof. */
    @Override public void destroy() { destroys.incrementAndGet(); }
    int destroyCallbacks() { return destroys.get(); }
    @Override public synchronized void close() throws IOException {
        if (closed) return;
        if (attempted) throw new IOException("Prior adapter disposal uncertain; no retry",failure);
        directories.requireReleased();
        attempted=true;
        try { delegate.close();closed=true; }
        catch (Throwable error) { failure=error;throw new IOException("Adapter disposal failed; retain caller resources",error); }
    }
}
