import java.lang.foreign.FunctionDescriptor;
import java.lang.foreign.Linker;
import java.lang.foreign.ValueLayout;

/** Native JVM/FFM prerequisite control. Does not open or mount a filesystem. */
public final class Prerequisites {
    public static void main(String[] args) throws Throwable {
        String os = System.getProperty("os.name");
        if (!os.toLowerCase().contains("dragonfly")) {
            throw new IllegalStateException("JVM must identify its genuine native DragonFly target: " + os);
        }
        Linker linker = Linker.nativeLinker();
        var getuid = linker.downcallHandle(linker.defaultLookup().find("getuid").orElseThrow(),
                FunctionDescriptor.of(ValueLayout.JAVA_INT));
        int uid = (int) getuid.invokeExact();
        if (uid != 1300) throw new IllegalStateException("expected native login UID 1300: " + uid);
        System.out.printf("{\"os\":\"%s\",\"arch\":\"%s\",\"java\":\"%s\",\"uid\":%d,\"native_linker\":true}%n",
                os, System.getProperty("os.arch"), Runtime.version(), uid);
    }
}
