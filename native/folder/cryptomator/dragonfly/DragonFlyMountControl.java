/* LGPL-3.0-or-later. Completion of the existing public FUSE loop. */
package org.cryptomator.jfuse.dragonfly;

public interface DragonFlyMountControl {
    void awaitLoop() throws java.io.IOException;
    void closeNormally() throws java.util.concurrent.TimeoutException;
}
