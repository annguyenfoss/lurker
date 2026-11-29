/* AGPL-3.0-only. Native entry point using the shared upstream vault operations. */
package org.lurker.cryptomator;

import java.nio.file.Path;
import java.util.Arrays;
import java.util.ServiceLoader;
import org.cryptomator.cryptofs.CryptoFileSystemProvider;
import org.cryptomator.integrations.mount.MountService;

public final class DragonFlyMain {
    private static Object filesystem,builder,mount;
    public static void main(String[] arguments) throws Exception {
        if (!System.getProperty("os.name").equals("DragonFlyBSD")) throw new IllegalStateException("Native DragonFly JVM required");
        if(arguments.length==1 && arguments[0].equals("--version")) {
            System.out.println("lurker-cryptomator DragonFly; cryptofs2.8.0; fuse-nio5.1.0");return;
        }
        if(arguments.length==1 && arguments[0].equals("--capabilities")) {
            System.out.println("{\"protocol\":1,\"init\":true,\"mount\":true,\"readonly\":false,\"password_stdin\":true,\"fenced_mountpoint_protocol\":0,\"managed_close_protocol\":0}");return;
        }
        boolean initialize=arguments.length==2 && arguments[0].equals("init");
        if(!initialize && !(arguments.length==3 && arguments[0].equals("mount"))) throw new IllegalArgumentException("Expected native init/mount");
        char[] password=Main.readPassword();
        if(initialize) {
            try { Main.initialize(Path.of(arguments[1]),password); }
            finally { Arrays.fill(password,'\0'); }
            System.out.println("{\"protocol\":1,\"status\":\"initialized\"}");return;
        }
        var vault=Path.of(arguments[1]);
        var crypto=CryptoFileSystemProvider.newFileSystem(vault,Main.properties(vault,password,false));
        filesystem=crypto;
        try {
            var service=ServiceLoader.load(MountService.class).stream()
                .filter(p->p.type().getName().endsWith(".DragonFlyFuseMountProvider"))
                .map(ServiceLoader.Provider::get).findFirst().orElseThrow();
            if(!service.isSupported()) throw new IllegalStateException("Native provider prerequisite unavailable");
            var attempt=service.forFileSystem(crypto.getPath("/"));builder=attempt;
            attempt.setMountpoint(Path.of(arguments[2]));attempt.setMountFlags(service.getDefaultMountFlags());
            var mounted=attempt.mount();mount=mounted;
            Arrays.fill(password,'\0');
            System.out.println("{\"protocol\":1,\"status\":\"mounted\"}");System.out.flush();
            if(!(mounted instanceof java.util.concurrent.Callable<?> proof)) throw new IllegalStateException("FUSE loop completion interface missing");
            proof.call(); // dispose after the ordinary native FUSE loop terminates
            crypto.close();filesystem=null;builder=null;mount=null;
            System.out.println("{\"protocol\":1,\"status\":\"closed\"}");System.out.flush();
        } catch(Throwable error) {
            Arrays.fill(password,'\0');
            System.err.println("Native close uncertainty; crypto/provider owners retained ("+error.getClass().getSimpleName()+")");
            // No shutdown hook, try-with-resources finally-close, exit or retry.
            for(;;) {
                try { Thread.sleep(1000); }
                catch(InterruptedException interrupted) { /* explicit proof remains required */ }
            }
        }
    }
}
