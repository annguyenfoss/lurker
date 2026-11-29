#!/usr/local/bin/python3.12
"""Development CLI/helper qualification; no archived mount service or allocator."""
import argparse
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys

from pilot import controlled, sha


def read_product(prefix, backend='gocryptfs'):
    """Verify either the development payload or the actual installed package."""
    record = prefix / 'manifest.json'
    if record.exists():
        controlled(record)
        manifest = json.loads(record.read_text())
    else:
        record = prefix / 'share/lurker/manifest.json'
        controlled(record)
        staged = json.loads(record.read_text())
        manifest = {'source': staged['source_commit'], 'package_manifest': str(record),
                    'sha256': {name: entry['sha256'] for name, entry in staged['files'].items() if 'sha256' in entry},
                    'symlinks': {name: entry['symlink'] for name, entry in staged['files'].items() if 'symlink' in entry}}
    engine = 'cryptomator/lurker-cryptomator' if backend == 'cryptomator' else backend
    required = {'bin/lurker', 'bin/lurker-helper', 'libexec/lurker/backends/' + engine,
                'libexec/lurker/backends/lurker-dragonfly-native'}
    if not required <= manifest['sha256'].keys():
        raise RuntimeError('Product manifest misses the selected CLI/helper/native payload')
    for name, expected in manifest['sha256'].items():
        if Path(name).is_absolute() or '..' in Path(name).parts:
            raise RuntimeError('Product manifest path escapes its prefix')
        controlled(prefix / name)
        if sha(prefix / name) != expected:
            raise RuntimeError('Installed product differs: ' + name)
    for name, expected in manifest.get('symlinks', {}).items():
        if not name.startswith('libexec/lurker/backends/cryptomator/runtime/legal/') or '..' in Path(name).parts:
            raise RuntimeError('Unexpected product symlink: ' + name)
        path = prefix / name
        controlled(path.parent)
        if not path.is_symlink() or path.lstat().st_uid != prefix.stat().st_uid or os.readlink(path) != expected:
            raise RuntimeError('Installed legal symlink differs: ' + name)
        target = path.resolve(strict=True)
        if not target.is_relative_to(prefix) or str(target.relative_to(prefix)) not in manifest['sha256']:
            raise RuntimeError('Legal symlink does not resolve to a verified payload file')
    return manifest


def install_product():
    if os.geteuid() == 0 or os.getuid() != os.geteuid():
        raise RuntimeError('Run the product pilot as the login user')
    checkout = Path(__file__).resolve().parents[4]
    job = Path(os.environ['LURKER_TEST_JOB_DIR'])
    commit = os.environ['LURKER_TEST_SOURCE_COMMIT']
    build = Path(os.environ['LURKER_DFLY_GO_SHARED_OUTPUT'])
    binaries = Path(os.environ['CARGO_TARGET_DIR']) / 'debug'
    upstream = json.loads((build / 'gocryptfs.json').read_text())
    patches = ['native/folder/gocryptfs/dragonfly/gocryptfs.patch',
               'native/folder/gocryptfs/dragonfly/go-fuse.patch']
    tool = upstream['native_mount_adapter']
    if (upstream['target'] != {'GOOS': 'dragonfly', 'GOARCH': 'amd64'}
            or upstream['patches'] != {name: sha(checkout / name) for name in patches}
            or tool['source_sha256'] != sha(Path(__file__).with_name('native.c'))):
        raise RuntimeError('Shared engine/native binding differs from the frozen source')
    inputs = {'bin/lurker': binaries / 'lurker', 'bin/lurker-helper': binaries / 'lurker-helper',
              'libexec/lurker/backends/gocryptfs': build / 'gocryptfs',
              'libexec/lurker/backends/lurker-dragonfly-native': build / 'lurker-dragonfly-native'}
    hashes = {name: sha(path) for name, path in inputs.items()}
    if (hashes['libexec/lurker/backends/gocryptfs'] != upstream['sha256']
            or hashes['libexec/lurker/backends/lurker-dragonfly-native'] != tool['sha256']):
        raise RuntimeError('Shared artifacts changed before installation')
    package = Path(os.environ['LURKER_NATIVE_CACHE_DIR']) / (job.name + '-package')
    source_args = ['--source-root', str(checkout), '--source-commit', commit,
                   '--source-manifest', str(job / 'source-manifest.json')]
    subprocess.run([sys.executable, str(checkout / 'scripts/stage-unix.py'), 'record', *source_args,
                    '--kind', 'binaries', '--directory', str(binaries),
                    '--cargo-log', str(job / 'product-rust-build.log'),
                    '--output', str(job / 'go-product-binaries.json')], check=True)
    subprocess.run([sys.executable, str(checkout / 'scripts/stage-unix.py'), 'stage', *source_args,
                    '--binaries', str(binaries), '--binary-manifest', str(job / 'go-product-binaries.json'),
                    '--select', 'gocryptfs', '--backend', 'gocryptfs=' + str(build),
                    '--output', str(package)], check=True)
    package_manifest = package / 'share/lurker/manifest.json'
    packaged = json.loads(package_manifest.read_text())['files']
    for name, expected in hashes.items():
        if packaged[name]['sha256'] != expected:
            raise RuntimeError('Staging changed a verified executable: ' + name)
    if any('symlink' in entry for entry in packaged.values()):
        raise RuntimeError('This Go-only development install expects regular payload files')
    inputs = {name: package / name for name in packaged}
    inputs['share/lurker/manifest.json'] = package_manifest
    hashes = {name: sha(path) for name, path in inputs.items()}
    prefix = Path('/usr/local/libexec') / ('lurker-go-product-' + commit[:12])
    controlled(prefix.parent)
    if prefix.exists():
        raise RuntimeError('Existing product pilot must be reconciled before reuse')
    installer = Path('/usr/bin/install')
    controlled(installer)
    for directory in sorted({(prefix / name).parent for name in inputs}):
        subprocess.run(['sudo', '-n', str(installer), '-d', '-o', 'root', '-g', 'wheel',
                        '-m', '0755', str(directory)], check=True)
    for name, source in inputs.items():
        subprocess.run(['sudo', '-n', str(installer), '-o', 'root', '-g', 'wheel',
                        '-m', '0555' if source.stat().st_mode & 0o111 else '0444',
                        str(source), str(prefix / name)], check=True)
        controlled(prefix / name)
        if sha(prefix / name) != hashes[name]:
            raise RuntimeError('Administrator-owned copy differs: ' + name)
    manifest = {'source': commit, 'phase': 'development CLI/helper pilot',
                'release_package': False, 'sha256': hashes, 'shared_builder': upstream,
                'staged_archive': str(package / 'package.tar.gz'),
                'staged_archive_sha256': sha(package / 'package.tar.gz')}
    manifest_path = job / 'go-product-manifest.json'
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n')
    subprocess.run(['sudo', '-n', str(installer), '-o', 'root', '-g', 'wheel', '-m', '0444',
                    str(manifest_path), str(prefix / 'manifest.json')], check=True)
    if json.loads((prefix / 'manifest.json').read_text()) != manifest:
        raise RuntimeError('Installed product pilot manifest differs')
    return prefix, manifest


def main():
    if os.geteuid() == 0 or os.getuid() != os.geteuid():
        raise RuntimeError('Run the product pilot as the login user')
    checkout = Path(__file__).resolve().parents[4]
    job = Path(os.environ['LURKER_TEST_JOB_DIR'])
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--helper-only', type=Path)
    parser.add_argument('--backend', choices=['gocryptfs', 'cryfs', 'cryptomator'], default='gocryptfs')
    parser.add_argument('--fixture-root', type=Path, default=Path('/tmp'),
                        help='Use an already mounted plain backing filesystem for helper fixtures')
    args = parser.parse_args()
    backend = args.backend
    helper_only = args.helper_only is not None
    if helper_only:
        prefix = args.helper_only
        manifest = read_product(prefix, backend)
    elif backend == 'gocryptfs':
        prefix, manifest = install_product()
    else:
        parser.error('Additional backends require --helper-only VERIFIED_PREFIX')
    payload = Path.home() / '.cache/lurker/native-fresh-20261127-dragonflybsd/evidence'
    report = {'status': 'running', 'manifest': manifest, 'prefix': str(prefix), 'commands': [],
              'harness_source': os.environ['LURKER_TEST_SOURCE_COMMIT'], 'helper_only': helper_only,
              'backend': backend, 'harness_sha256': sha(Path(__file__)),
              'payload_harness_sha256': sha(checkout / 'scripts/test-mounted-payload.py')}

    def save():
        temporary = job / 'go-product-result.tmp'
        temporary.write_text(json.dumps(report, indent=2) + '\n')
        temporary.replace(job / 'go-product-result.json')

    def run(args, data=None, timeout=180):
        entry = {'argv': list(map(str, args))}
        report['commands'].append(entry)
        save()
        child = subprocess.Popen(entry['argv'], stdin=subprocess.PIPE if data else subprocess.DEVNULL,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        entry['pid'] = child.pid
        save()
        # Observation timeout preserves the child; no force/kill cleanup.
        out, err = child.communicate(input=data, timeout=timeout)
        entry.update(exit=child.returncode, stdout=out.decode(), stderr=err.decode())
        save()
        if child.returncode:
            raise RuntimeError('Product command failed; inspect go-product-result.json')
        return out

    save()
    try:
        for auto in ([] if helper_only else [False, True]):
            args = [sys.executable, checkout / 'scripts/test-backends.py', '--binary', prefix / 'bin/lurker',
                    '--backend', 'gocryptfs', '--native-folder-authorization', '--commit', manifest['source'],
                    '--root', '/tmp', '--payload', payload, '--timeout', '120']
            if auto:
                args.append('--auto-detect')
            run(args, timeout=600)
        fixture = args.fixture_root / ('lg-helper-' + secrets.token_hex(6))
        fixture.mkdir(mode=0o700)
        source, target = fixture / 'vault', fixture / 'mount'
        secret = secrets.token_urlsafe(32)
        with open(fixture / 'secret', 'x', opener=lambda p, flags: os.open(p, flags, 0o600)) as f:
            f.write(secret + '\n')
        report['helper_fixture'] = str(fixture)

        def helper(action, **fields):
            command = dict(action=action, privilege_mode='privileged', volume_type=backend, **fields)
            response = json.loads(run([prefix / 'bin/lurker-helper', 'run'], json.dumps(command).encode()))
            if not response['ok']:
                raise RuntimeError('Shared helper refused operation; retained helper fixture')
            return response

        helper('create', target=str(source), source_kind='directory', cipher='aes',
               force=False, passphrase=secret)
        if source.stat().st_uid != os.getuid() or source.stat().st_mode & 0o077:
            raise RuntimeError('New ciphertext directory is not private to the caller')
        for phase in ['write', 'append', 'verify']:
            helper('mount', source=str(source), mountpoint=str(target), passphrase=secret)
            listing = json.loads(run([prefix / 'bin/lurker-helper', 'list-native']))
            if not listing['ok'] or len([row for row in listing['volumes'] if row['source_path'] == str(source)
                    and row['mountpoint'] == str(target) and row['privilege_mode'] == 'privileged']) != 1:
                raise RuntimeError('Authorized discovery omitted the owned helper mount')
            rows = json.loads(run(['sudo', '-n', prefix / 'libexec/lurker/backends/lurker-dragonfly-native', 'mounts']))
            owned = [row for row in rows if row['target'] == str(target) and row['filesystem'] == 'fuse' and not row['readonly']]
            if len(owned) != 1:
                raise RuntimeError('Helper did not publish one native writable mount')
            state = Path(owned[0]['source']).parent
            process = json.loads(run(['sudo', '-n', '/bin/cat', state / 'backend-process.json']))
            observed = json.loads(run(['sudo', '-n', prefix / 'libexec/lurker/backends/lurker-dragonfly-native', 'process', str(process['pid'])]))
            engine_uid = 0 if backend == 'cryfs' else os.getuid()
            if any(observed[key] != engine_uid for key in ['uid', 'ruid', 'svuid']):
                raise RuntimeError('Helper backend does not have the required execution identity')
            run([sys.executable, checkout / 'scripts/test-mounted-payload.py', phase, target, payload])
            helper('unmount', target=str(target))
            if os.path.ismount(target):
                raise RuntimeError('Helper close left the owned target mounted')
        report['status'] = ('passed-shared-helper-development-lifecycle' if helper_only
                            else 'passed-shared-cli-and-helper-development-lifecycle')
    except BaseException as error:
        report.update(status='failed-retained', error=repr(error))
        raise
    finally:
        save()
        print(json.dumps({'status': report['status'], 'result': str(job / 'go-product-result.json')}), flush=True)


if __name__ == '__main__':
    main()
