"""Build the native jFUSE module using upstream's header-generation procedure."""
import hashlib
from pathlib import Path
import shutil
import subprocess
import zipfile

INPUTS = {
    'jfuse-api-0.7.3-sources.jar': ('org.cryptomator:jfuse-api:0.7.3:jar:sources', '2e26b00f7722e3c218e19b0db677726856a47cabc1f104bfb35501094a102aca'),
    'jfuse-mac-0.7.3-sources.jar': ('org.cryptomator:jfuse-mac:0.7.3:jar:sources', '7c8d4137a587fa85c9f58b1bc2ac1274685247e916728c8a301057d93364b422'),
    'fuse-nio-adapter-5.1.0-sources.jar': ('org.cryptomator:fuse-nio-adapter:5.1.0:jar:sources', '479f1aa10f00f08b83c970d855daaf38da8c027213e3c4a9d280c02e30be3a3d'),
    'annotations-26.0.2.jar': ('org.jetbrains:annotations:26.0.2:jar', '2037be378980d3ba9333e97955f3b2cde392aa124d04ca73ce2eee6657199297'),
}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def extract(archive, output, platform=False):
    with zipfile.ZipFile(archive) as source:
        for name in source.namelist():
            path = Path(name)
            if path.is_absolute() or '..' in path.parts:
                raise SystemExit('Unsafe jFUSE source archive path')
            if not name.endswith('.java') or (platform and '/extr/' in name):
                continue
            text = source.read(name).decode().replace('\r\n', '\n')
            if platform:
                name = name.replace('/mac/', '/dragonfly/').replace('MacFuseBuilder', 'DragonFlyFuseBuilder').replace('MacErrno', 'DragonFlyErrno')
                text = text.replace('org.cryptomator.jfuse.mac', 'org.cryptomator.jfuse.dragonfly').replace('MacFuseBuilder', 'DragonFlyFuseBuilder').replace('MacErrno', 'DragonFlyErrno')
            target = output / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text)


def build(project, stage, java_home, maven, env, date):
    adapter = project / 'dragonfly'
    work = project / 'target/dragonfly'
    work.mkdir()
    modules = stage / 'mods'
    crypto_names = ['cryptofs-2.8.0.jar', 'cryptolib-2.2.0.jar', 'siv-mode-1.5.2.jar']
    crypto = {n: digest(modules / n) for n in crypto_names}
    commands = []

    def run(argv, cwd=None):
        commands.append(list(map(str, argv)))
        subprocess.run(commands[-1], cwd=cwd, env=env, check=True)

    for name, (artifact, expected) in INPUTS.items():
        run([maven, '-B', '-q', '-f', project / 'pom.xml',
             'org.apache.maven.plugins:maven-dependency-plugin:3.8.1:copy',
             '-Dartifact=' + artifact, '-DoutputDirectory=' + str(work)])
        if digest(work / name) != expected:
            raise SystemExit('DragonFly source checksum mismatch: ' + name)

    api, platform, nio = (work / n for n in ['api-source', 'platform-source', 'nio-source'])
    extract(work / 'jfuse-api-0.7.3-sources.jar', api)
    extract(work / 'jfuse-mac-0.7.3-sources.jar', platform, platform=True)
    extract(work / 'fuse-nio-adapter-5.1.0-sources.jar', nio)
    info = api / 'module-info.java'
    info.write_text(info.read_text().replace('org.cryptomator.jfuse.mac,', 'org.cryptomator.jfuse.mac, org.cryptomator.jfuse.dragonfly,'))
    os_enum = api / 'org/cryptomator/jfuse/api/platforms/OperatingSystem.java'
    text = os_enum.read_text().replace('\tUNKNOWN;', '\tDRAGONFLY,\n\tUNKNOWN;')
    text = text.replace('if (OS_NAME.contains("linux")) {',
                        'if (OS_NAME.equals("dragonfly") || OS_NAME.equals("dragonflybsd")) {\n'
                        '\t\t\treturn DRAGONFLY;\n\t\t} else if (OS_NAME.contains("linux")) {')
    os_enum.write_text(text)
    for patch in ['native-layout.patch', 'loop-completion.patch']:
        run(['patch', '--batch', '--forward', '--fuzz=0', '-p1', '-i', adapter / patch], cwd=platform)
    info = platform / 'module-info.java'
    info.write_text(info.read_text().replace('\tprovides FuseBuilder',
                    '\texports org.cryptomator.jfuse.dragonfly to org.cryptomator.frontend.fuse;\n\n\tprovides FuseBuilder'))
    for name in ['DragonFlyNative.java', 'DragonFlyMountControl.java']:
        shutil.copy2(adapter / name, platform / 'org/cryptomator/jfuse/dragonfly' / name)

    jextract = shutil.which('jextract', path=env['PATH'])
    if not jextract:
        raise SystemExit('Native DragonFly jextract is a build prerequisite')
    generated = platform / 'org/cryptomator/jfuse/dragonfly/extr'
    specifications = [
        ('fuse', '/usr/local/include/fuse/fuse.h',
         {'function': ['fuse_parse_cmdline', 'fuse_mount', 'fuse_new', 'fuse_loop', 'fuse_loop_mt', 'fuse_exit', 'fuse_unmount', 'fuse_destroy'],
          'typedef': ['fuse_fill_dir_t'],
          'struct': ['fuse_operations', 'fuse_file_info', 'stat', 'statvfs', 'timespec', 'uuid', 'fuse_conn_info', 'fuse_args']}),
        ('errno', '/usr/include/errno.h',
         {'constant': ['ENOENT', 'ENOSYS', 'ENOMEM', 'EACCES', 'EIO', 'EROFS', 'EBADF', 'EEXIST', 'ENOTDIR', 'EISDIR', 'ENOTEMPTY', 'ENOTSUP', 'EINVAL', 'ERANGE', 'ENOLCK', 'ENAMETOOLONG', 'ENOATTR', 'E2BIG']}),
        ('stat', '/usr/include/sys/stat.h', {'constant': ['UTIME_NOW', 'UTIME_OMIT']}),
        ('fcntl', '/usr/include/fcntl.h', {'constant': ['O_RDONLY', 'O_WRONLY', 'O_RDWR', 'O_APPEND', 'O_CREAT', 'O_TRUNC', 'O_EXCL', 'O_SYNC']}),
    ]
    for package, header, selections in specifications:
        argv = [jextract, '-I', '/usr/include', '-D_FILE_OFFSET_BITS=64', '-DFUSE_USE_VERSION=29',
                '--output', str(platform), '--target-package', 'org.cryptomator.jfuse.dragonfly.extr.' + package,
                '--header-class-name', package + '_h']
        for kind, names in selections.items():
            for name in names:
                argv.extend(['--include-' + kind, name])
        run([*argv, header])

    info = nio / 'module-info.java'
    text = info.read_text().replace('requires org.cryptomator.jfuse;',
            'requires org.cryptomator.jfuse;\n\trequires org.cryptomator.jfuse.dragonfly;\n\trequires org.cryptomator.cryptofs;')
    info.write_text(text.replace('provides MountService with ',
            'provides MountService with org.cryptomator.frontend.fuse.mount.DragonFlyFuseMountProvider, '))
    for name in ['DragonFlyFuseMountProvider.java', 'DragonFlyDeferredAdapter.java', 'DragonFlyDirectorySync.java']:
        shutil.copy2(adapter / name, nio / 'org/cryptomator/frontend/fuse/mount' / name)

    def compile_module(source, name):
        classes = work / (name + '-classes')
        classes.mkdir()
        listing = work / (name + '-sources.txt')
        listing.write_text('\n'.join(str(f) for f in sorted(source.rglob('*.java'))) + '\n')
        run([java_home / 'bin/javac', '--release', '25', '-proc:none', '--module-path',
             str(modules) + ':' + str(work / 'annotations-26.0.2.jar'), '-d', classes, '@' + str(listing)])
        run([java_home / 'bin/jar', '--create', '--date=' + date, '--file', modules / (name + '.jar'), '-C', classes, '.'])

    compile_module(api, 'jfuse-api-0.7.3')
    compile_module(platform, 'jfuse-dragonfly-0.7.3')
    compile_module(nio, 'fuse-nio-adapter-5.1.0')
    classes = work / 'entry-classes'
    classes.mkdir()
    run([java_home / 'bin/javac', '--release', '25', '--module-path', modules,
         '--patch-module', 'org.lurker.cryptomator=' + str(adapter), '-d', classes, adapter / 'DragonFlyMain.java'])
    run([java_home / 'bin/jar', '--update', '--date=' + date, '--file', modules / 'lurker-cryptomator-1.0.0.jar', '-C', classes, '.'])
    if crypto != {n: digest(modules / n) for n in crypto_names}:
        raise SystemExit('DragonFly integration changed a locked crypto library')
    return {'sources': {n: {'artifact': a, 'sha256': h} for n, (a, h) in INPUTS.items()},
            'commands': commands, 'jextract': subprocess.check_output([jextract, '--version'], env=env, stderr=subprocess.STDOUT, text=True).strip(),
            'headers': {h: digest(h) for _, h, _ in specifications},
            'generated': {str(f.relative_to(platform)): digest(f) for f in sorted(generated.rglob('*.java'))},
            'crypto_unchanged': crypto,
            'jars': {n: digest(modules / n) for n in ['jfuse-api-0.7.3.jar', 'jfuse-dragonfly-0.7.3.jar', 'fuse-nio-adapter-5.1.0.jar', 'lurker-cryptomator-1.0.0.jar']}}
