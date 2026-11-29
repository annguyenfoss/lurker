#!/usr/local/bin/python3.12
"""Actual helper refusal/retry and namespace tests; retain all failed resources."""
import argparse
import json
import os
from pathlib import Path
import secrets
import subprocess

from product import install_product, read_product


def main():
    if os.geteuid() == 0 or os.getuid() != os.geteuid():
        raise RuntimeError('Run the recovery controller as the login user')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--product-prefix', type=Path)
    options = parser.parse_args()
    if options.product_prefix:
        prefix = options.product_prefix
        manifest = read_product(prefix)
    else:
        prefix, manifest = install_product()
    job = Path(os.environ['LURKER_TEST_JOB_DIR'])
    fixture = Path('/tmp') / ('lg-recover-' + secrets.token_hex(6))
    fixture.mkdir(mode=0o700)
    cipher, plain = fixture / 'cipher', fixture / 'plain'
    cipher.mkdir(mode=0o700)
    plain.mkdir(mode=0o700)
    source, target = cipher / 'vault', plain / 'mount'
    secret = secrets.token_urlsafe(32)
    with open(fixture / 'secret', 'x', opener=lambda p, flags: os.open(p, flags, 0o600)) as stream:
        stream.write(secret + '\n')
    report = dict(status='running', prefix=str(prefix), manifest=manifest,
                  fixture=str(fixture), commands=[], checks=[])

    def save():
        temporary = job / 'go-recovery-result.tmp'
        temporary.write_text(json.dumps(report, indent=2) + '\n')
        temporary.replace(job / 'go-recovery-result.json')

    def run(args, data=None, expected=0):
        entry = dict(argv=list(map(str, args)))
        report['commands'].append(entry)
        save()
        child = subprocess.Popen(entry['argv'], stdin=subprocess.PIPE if data else subprocess.DEVNULL,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        entry['pid'] = child.pid
        save()
        # Observation timeout leaves the child/resources intact for inspection.
        out, err = child.communicate(data, timeout=180)
        entry.update(exit=child.returncode, stdout=out.decode(), stderr=err.decode())
        save()
        if child.returncode != expected:
            raise RuntimeError('Unexpected command result; inspect retained recovery report')
        return out

    def check(name, condition):
        report['checks'].append(dict(name=name, passed=bool(condition)))
        save()
        if not condition:
            raise RuntimeError('Recovery check failed: ' + name)

    def helper(action, ok=True, **fields):
        request = dict(action=action, volume_type='gocryptfs', privilege_mode='privileged', **fields)
        response = json.loads(run([prefix / 'bin/lurker-helper', 'run'], json.dumps(request).encode()))
        check(action + (' accepted' if ok else ' refused'), response['ok'] == ok)
        return response

    registry = Path('/var/run/lurker-folders-' + str(os.getuid()))

    def active():
        return set(run(['sudo', '-n', '/bin/ls', '-1', registry]).decode().splitlines())

    def listing():
        return json.loads(run([prefix / 'bin/lurker-helper', 'list-native']))

    def mounted_session():
        rows = json.loads(run([prefix / 'libexec/lurker/backends/lurker-dragonfly-native', 'mounts']))
        rows = [row for row in rows if row['target'] == str(target) and row['filesystem'] == 'fuse']
        check('one native target', len(rows) == 1)
        return json.loads(run(['sudo', '-n', '/bin/cat', Path(rows[0]['source']).parent / 'session.json']))

    def mount():
        helper('mount', source=str(source), mountpoint=str(target), passphrase=secret)

    save()
    try:
        helper('create', target=str(source), source_kind='directory', cipher='aes', force=False,
               passphrase=secret)
        before = active()
        source.chmod(0o755)
        helper('mount', ok=False, source=str(source), mountpoint=str(target), passphrase=secret)
        check('public source refusal leaves no empty session', active() == before)
        check('listing remains usable after source refusal', listing()['ok'])
        source.chmod(0o700)
        mount()
        helper('unmount', target=str(target))
        target.chmod(0o755)
        helper('mount', ok=False, source=str(source), mountpoint=str(target), passphrase=secret)
        check('public target refusal leaves no empty session', active() == before)
        target.chmod(0o700)
        mount()
        original_source = source.stat()
        moved = fixture / 'moved'
        cipher.rename(moved)
        cipher.mkdir(mode=0o700)
        source.mkdir(mode=0o700)
        replacement = source.stat()
        payload = os.urandom(65536)
        with (target / 'application').open('xb') as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        helper('unmount', ok=False, target=str(source))
        check('source replacement does not replace the live mount', (target / 'application').read_bytes() == payload)
        helper('unmount', target=str(target))
        check('replacement source untouched', source.stat().st_ino == replacement.st_ino and not list(source.iterdir()))
        source.rmdir()
        cipher.rmdir()
        moved.rename(cipher)
        check('original source restored', source.stat().st_ino == original_source.st_ino)
        mount()
        check('held source preserved ciphertext across ancestor rename', (target / 'application').read_bytes() == payload)
        moved_plain = fixture / 'moved-plain'
        plain.rename(moved_plain)
        plain.mkdir(mode=0o700)
        target.mkdir(mode=0o700)
        (target / 'sentinel').write_bytes(b'replacement target\n')
        helper('unmount', ok=False, target=str(target))
        helper('unmount', target=str(source))
        check('old target replacement untouched', (target / 'sentinel').read_bytes() == b'replacement target\n')
        target = moved_plain / 'mount'
        mount()
        check('target ancestor rename retains original data', (target / 'application').read_bytes() == payload)
        template = mounted_session()
        helper('unmount', target=str(target))

        # Deterministic negative input to the actual supervisor. This is an
        # explicitly constructed stale test journal, never a positive receipt.
        saved = cipher / 'saved-vault'
        source.rename(saved)
        source.mkdir(mode=0o700)
        for name in ['process', 'supervisor', 'mount_identity', 'mounted_directory', 'fence']:
            template[name] = None
        negative = registry / ('session-negative-' + secrets.token_hex(6))
        local_record = fixture / 'negative-session.json'
        with open(local_record, 'x', opener=lambda p, flags: os.open(p, flags, 0o600)) as stream:
            json.dump(template, stream)
        report['constructed_negative_session'] = str(negative)
        run(['sudo', '-n', '/usr/bin/install', '-d', '-o', 'root', '-g', 'wheel', '-m', '0700', negative])
        run(['sudo', '-n', '/usr/bin/install', '-o', 'root', '-g', 'wheel', '-m', '0600',
             local_record, negative / 'session.json'])
        run(['sudo', '-n', prefix / 'bin/lurker-helper', '--lurker-folder-supervisor', negative,
             prefix / 'libexec/lurker/backends/gocryptfs', 'mount'], (secret + '\n').encode(), expected=1)
        result = json.loads(run(['sudo', '-n', '/bin/cat', negative / 'backend-result.json']))
        check('prepare refusal is an unsuccessful backend result', result['code'] is None
              and result['signal'] is None and result['closed_ack'] is False)
        files = run(['sudo', '-n', '/bin/ls', '-1', negative]).decode().splitlines()
        check('prepare refusal starts no backend or native mount', set(files) == {'session.json', 'backend-result.json'})
        response = helper('unmount', ok=False, target=str(target))
        check('failed startup is archived without claiming clean close', 'Failed unmounted startup retained' in json.dumps(response)
              and negative.name not in active())
        check('listing remains usable after prepare refusal', listing()['ok'])
        source.rmdir()
        saved.rename(source)
        mount()
        check('retry after prepare refusal preserves data', (target / 'application').read_bytes() == payload)
        helper('unmount', target=str(target))
        check('all new active sessions closed', {n for n in active() if n.startswith('session-')} ==
              {n for n in before if n.startswith('session-')})
        report['status'] = 'passed'
    except BaseException as error:
        report.update(status='failed-retained', error=repr(error))
        raise
    finally:
        save()
        print(json.dumps(dict(status=report['status'], result=str(job / 'go-recovery-result.json'))), flush=True)


if __name__ == '__main__':
    main()
