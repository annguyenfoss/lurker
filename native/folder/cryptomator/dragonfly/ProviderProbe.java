package org.lurker.dragonflyjfuse.tests;

import java.nio.file.*;
import java.util.ServiceLoader;
import org.cryptomator.integrations.mount.MountService;
import org.cryptomator.jfuse.api.FuseBuilder;
import org.cryptomator.frontend.fuse.*;

/** Registration, actual native FileStore factory and unmounted arena controls. */
public final class ProviderProbe {
    public static void main(String[] args) throws Exception {
        if(!System.getProperty("os.name").equals("DragonFlyBSD")) throw new AssertionError("Genuine native JVM required");
        var builder=FuseBuilder.getSupported();
        if(!builder.getClass().getName().equals("org.cryptomator.jfuse.dragonfly.amd64.DragonFlyFuseBuilder"))
            throw new AssertionError("Wrong native builder");
        var service=ServiceLoader.load(MountService.class).stream()
            .filter(p->p.type().getName().endsWith(".DragonFlyFuseMountProvider"))
            .map(ServiceLoader.Provider::get).findFirst().orElseThrow();
        if(!service.isSupported()) throw new AssertionError("Native prerequisite/provider unavailable");
        var flags=service.getDefaultMountFlags();
        if(!flags.contains("-s ") || !flags.contains("-odefault_permissions") || !flags.contains("-oumask=077") || flags.contains("allow_other"))
            throw new AssertionError("Unexpected native profile");
        Path directory=Path.of(args[0]);
        var attempt=service.forFileSystem(directory);
        if(!(attempt instanceof AutoCloseable closer)) throw new AssertionError("Owned attempt missing");
        closer.close();
        builder.setLibraryPath(Path.of("/usr/local/lib/libfuse3.so.4").toRealPath().toString());
        boolean fsync,fsyncdir;
        try(var adapter=ReadWriteAdapter.create(builder.errno(),directory,254,FileNameTranscoder.transcoder(),true)) {
            fsync=adapter.supportedOperations().stream().anyMatch(o->o.name().equals("FSYNC"));
            fsyncdir=adapter.supportedOperations().stream().anyMatch(o->o.name().equals("FSYNCDIR"));
            try(var fuse=builder.build(adapter)) { /* no native handle; close callback arena */ }
        }
        if(!fsync || fsyncdir) throw new AssertionError("Upstream sync inventory changed");
        System.out.println("{\"native_os\":\"DragonFlyBSD\",\"native_builder_selected\":true,\"provider_registered\":true,"
            +"\"plain_native_filestore_factory_exercised\":true,\"cryptofs_factory_exercised\":false,"
            +"\"fsync_registered\":true,\"fsyncdir_registered\":false,\"mount_invoked\":false}");
    }
}
