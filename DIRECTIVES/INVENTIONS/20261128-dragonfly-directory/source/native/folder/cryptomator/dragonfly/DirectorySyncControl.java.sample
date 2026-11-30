package org.cryptomator.frontend.fuse.mount;

import org.cryptomator.cryptofs.CryptoFileSystemProperties;
import org.cryptomator.cryptofs.CryptoFileSystemProvider;
import org.cryptomator.cryptolib.api.CryptorProvider;
import org.cryptomator.cryptolib.api.Masterkey;
import org.cryptomator.jfuse.api.FileInfo;
import org.cryptomator.jfuse.api.FuseBuilder;
import java.lang.reflect.Proxy;
import java.net.URI;
import java.nio.file.*;
import java.security.SecureRandom;

/** Actual CryptoFS/native-directory handles; no mount or privileged execution. */
public final class DirectorySyncControl {
    private static void require(boolean condition) {
        if (!condition) throw new AssertionError("Native directory-sync control failed");
    }
    public static void main(String[] args) throws Exception {
        require(System.getProperty("os.name").equals("DragonFlyBSD"));
        Path vault=Files.createDirectory(Path.of(args[0]).resolve("directory-sync-vault"));
        try (var key=Masterkey.generate(new SecureRandom())) {
            var properties=CryptoFileSystemProperties.cryptoFileSystemProperties()
                .withCipherCombo(CryptorProvider.Scheme.SIV_GCM).withKeyLoader(ignored->key.copy()).build();
            CryptoFileSystemProvider.initialize(vault,properties,URI.create("test:ephemeral-native-control"));
            try (var crypto=CryptoFileSystemProvider.newFileSystem(vault,properties)) {
                var errno=FuseBuilder.getSupported().errno();
                var directories=new DragonFlyDirectorySync(crypto.getPath("/"),errno);
                long[] handle={0};
                FileInfo info=(FileInfo)Proxy.newProxyInstance(FileInfo.class.getClassLoader(),new Class<?>[]{FileInfo.class},
                    (proxy,method,values)->switch (method.getName()) {
                        case "getFh" -> handle[0];
                        case "setFh" -> { handle[0]=(long)values[0];yield null; }
                        default -> throw new UnsupportedOperationException(method.getName());
                    });
                require(directories.sync(info)==-errno.ebadf());
                require(directories.open("/absent",info)==-errno.enotdir());
                Path child=Files.createDirectory(crypto.getPath("/before"));
                Path actual=crypto.getCiphertextPath(child);
                require(directories.open("/before",info)==0);
                boolean refused=false;
                try { directories.requireReleased(); } catch (java.io.IOException expected) { refused=true; }
                require(refused);
                Files.move(child,crypto.getPath("/after"));
                require(actual.equals(crypto.getCiphertextPath(crypto.getPath("/after"))));
                require(directories.sync(info)==0);
                require(directories.release(info)==0);
                require(directories.sync(info)==-errno.ebadf());
                require(directories.release(info)==-errno.ebadf());
                directories.requireReleased();
                Files.delete(crypto.getPath("/after"));
                require(directories.open("/",info)==0);
                require(directories.sync(info)==0);
                require(directories.release(info)==0);
                directories.requireReleased();
            }
        }
        System.out.println("{\"native_directory_force\":true,\"cryptofs_public_mapping\":true,"
            +"\"held_across_rename\":true,\"invalid_and_released_handle_refused\":true,\"live_handle_close_refused\":true}");
    }
}
