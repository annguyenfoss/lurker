/* LGPL-3.0-or-later. Native DragonFly FFM platform identity and trusted library checks. */
package org.cryptomator.jfuse.dragonfly;

import java.lang.foreign.*;
import java.lang.invoke.MethodHandle;
import java.nio.file.*;

public final class DragonFlyNative {
    private DragonFlyNative() {}
    private static final Linker LINKER=Linker.nativeLinker();
    private static MethodHandle identity(String name) {
        return LINKER.downcallHandle(LINKER.defaultLookup().find(name).orElseThrow(),FunctionDescriptor.of(ValueLayout.JAVA_INT));
    }
    private static final MethodHandle UID=identity("getuid"),EUID=identity("geteuid"),GID=identity("getgid"),EGID=identity("getegid");
    private static int number(MethodHandle function) {
        try { return (int)function.invokeExact(); }
        catch(Throwable error) { throw new IllegalStateException("Native identity unavailable",error); }
    }
    public static int uid() { return number(UID); }
    public static int gid() { return number(GID); }
    public static void requireLoginUser() {
        if (!System.getProperty("os.name").equals("DragonFlyBSD") || !System.getProperty("os.arch").equals("amd64")
                || uid()<=0 || uid()!=number(EUID) || gid()!=number(EGID))
            throw new UnsupportedOperationException("Native DragonFly unprivileged caller required");
    }
    public static Path trustedLibrary(String name) throws java.io.IOException {
        Path alias=Path.of(name),resolved=alias.toRealPath();
        for(Path path:new Path[]{alias,resolved}) for(Path p=path;p!=null;p=p.getParent()) {
            if ((int)Files.getAttribute(p,"unix:uid",LinkOption.NOFOLLOW_LINKS)!=0
                    || (!Files.isSymbolicLink(p) && ((int)Files.getAttribute(p,"unix:mode",LinkOption.NOFOLLOW_LINKS)&0022)!=0))
                throw new java.io.IOException("Untrusted native library ancestry");
        }
        if (!Files.isRegularFile(resolved)) throw new java.io.IOException("Native library absent");
        return resolved;
    }
}
