	/* Only the native root broker publishes/unmounts. Keep startup attempts,
	 * callback memory and the actual FUSE object strongly reachable on failure. */
	private static final java.util.Set<FuseImpl> RETAINED=java.util.concurrent.ConcurrentHashMap.newKeySet();
	private final java.util.concurrent.CountDownLatch nativeInit=new java.util.concurrent.CountDownLatch(1);
	private final java.util.concurrent.ExecutorService nativeExecutor=java.util.concurrent.Executors.newSingleThreadExecutor(
		Thread.ofPlatform().name("jfuse-dragonfly-loop").daemon(false).factory());
	private MemorySegment nativeFuse;
	private java.util.concurrent.Future<Integer> nativeLoop;
	private boolean mountAttempted,nativeDisposed;

	@Override
	public synchronized void mount(String program,java.nio.file.Path target,String... flags) throws FuseMountFailedException {
		if(mountAttempted || !fuseArena.scope().isAlive()) throw new IllegalStateException("Native session cannot be reused");
		try {
			var point=target.toAbsolutePath().normalize();
			if(!point.toString().matches("/var/run/ldf-[a-z0-9-]+/m")
					|| !point.equals(target.toRealPath()) || !java.nio.file.Files.isDirectory(point,java.nio.file.LinkOption.NOFOLLOW_LINKS)
					|| (int)java.nio.file.Files.getAttribute(point,"unix:uid")!=0
					|| ((int)java.nio.file.Files.getAttribute(point,"unix:mode")&07777)!=0
					|| (int)java.nio.file.Files.getAttribute(point.getParent(),"unix:uid")!=0
					|| ((int)java.nio.file.Files.getAttribute(point.getParent(),"unix:mode")&0022)!=0)
				throw new java.io.IOException("Broker-owned protected target required");
		} catch(java.io.IOException error) { throw new FuseMountFailedException(error.getMessage()); }
		mountAttempted=true;RETAINED.add(this);
		var args=new java.util.ArrayList<String>();args.add(program);args.addAll(java.util.List.of(flags));
		args.add("-f");args.add(target.toString());
		nativeFuse=createFuseFS(parseArgs(args));
		nativeLoop=nativeExecutor.submit(()->DragonFlyNative.loop(nativeFuse));
		try {
			long end=System.nanoTime()+java.util.concurrent.TimeUnit.SECONDS.toNanos(15);
			while(!nativeInit.await(10,java.util.concurrent.TimeUnit.MILLISECONDS)) {
				if(nativeLoop.isDone() || System.nanoTime()>=end)
					throw new FuseMountFailedException("Native INIT unconfirmed; retain callback and crypto owners");
			}
			if(nativeLoop.isDone()) throw new FuseMountFailedException("Native loop ended during startup; retain owners");
		} catch(InterruptedException error) {
			Thread.currentThread().interrupt();throw new FuseMountFailedException("Startup interrupted; retain owners");
		}
	}

	@Override
	protected FuseMount mount(List<String> args) { throw new UnsupportedOperationException("Broker-only native mount"); }

	@Override
	public void awaitBrokerClose() throws java.io.IOException,InterruptedException {
		if(nativeLoop==null) throw new java.io.IOException("Native startup incomplete; retain owners");
		try {
			if(nativeLoop.get()!=0) throw new java.io.IOException("Native loop/proof failed; retain owners");
		} catch(java.util.concurrent.ExecutionException error) { throw new java.io.IOException("Native loop uncertain; retain owners",error); }
	}

	@Override
	public synchronized void closeNormally() throws java.io.IOException,java.util.concurrent.TimeoutException {
		if(!fuseArena.scope().isAlive()) return;
		if(mountAttempted && !nativeDisposed) {
			if(nativeLoop==null || nativeFuse==null) throw new java.io.IOException("Startup unresolved; retain owners");
			try {
				if(nativeLoop.get(10,java.util.concurrent.TimeUnit.SECONDS)!=0) throw new java.io.IOException("Native loop/proof failed; retain owners");
			} catch(InterruptedException error) {
				Thread.currentThread().interrupt();throw new java.io.IOException("Close interrupted; retain owners",error);
			} catch(java.util.concurrent.ExecutionException error) { throw new java.io.IOException("Native loop uncertain; retain owners",error); }
			DragonFlyNative.dispose(nativeFuse);nativeDisposed=true;
		}
		nativeExecutor.shutdown();
		try {
			if(!nativeExecutor.awaitTermination(1,java.util.concurrent.TimeUnit.SECONDS))
				throw new java.util.concurrent.TimeoutException("Native executor active; retain callback arena");
		} catch(InterruptedException error) {
			Thread.currentThread().interrupt();throw new java.util.concurrent.TimeoutException("Close interrupted; retain callback arena");
		}
		fuseArena.close();RETAINED.remove(this);
	}

	@Override
	public synchronized void close() throws java.util.concurrent.TimeoutException {
		try { closeNormally(); }
		catch(java.io.IOException error) {
			var retained=new java.util.concurrent.TimeoutException("Native close refused; retain owners");retained.initCause(error);throw retained;
		}
	}
