"""Owner-local signing for the SEPARATE package. No private material goes to Git/CI.

CI compiles and aligns; an offline owner signer signs and pins the certificate.
Unlike the historical CI key, this encrypted PKCS12 has a downloadable owner backup.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import secrets
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / 'android/next-signing-identity.json'
PACKAGE = 'ir.pestino.app.next'
ALIAS = 'pestino-next-release'


def run(args, **kwargs):
    result = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)
    if result.returncode:
        raise RuntimeError('Signing operation failed; private diagnostics suppressed. No replacement key generated.')
    return result.stdout


def source_digest():
    names = run(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')
    selected = sorted(n for n in names if n and (
        n.startswith(('src/', 'public/', 'android/', 'tools/', '.github/')) or
        n in {'package.json', 'package-lock.json', 'index.html', 'capacitor.config.ts', 'vite.config.ts', 'tsconfig.json', 'tsconfig.node.json'}))
    digest = hashlib.sha256()
    for name in selected:
        digest.update(name.encode() + b'\0')
        digest.update((ROOT / name).read_bytes())
        digest.update(b'\0')
    return digest.hexdigest()


# Test/workflow-only edits do not change an already compiled APK. Compare the
# actual build inputs to the recorded source revision, not to test harness code.
APK_INPUTS = ['src', 'public', 'android', 'package.json', 'package-lock.json',
              'index.html', 'capacitor.config.ts', 'vite.config.ts', 'tsconfig.json',
              'tsconfig.node.json', 'tools/build-standalone.mjs']


def build_inputs_unchanged(record):
    ref = record.get('source_commit', '')
    if len(ref) != 40 or any(c not in '0123456789abcdef' for c in ref):
        return False
    ancestor = subprocess.run(['git', 'merge-base', '--is-ancestor', ref, 'HEAD'], cwd=ROOT,
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if ancestor.returncode:
        return False
    return subprocess.run(['git', 'diff', '--quiet', ref, '--', *APK_INPUTS], cwd=ROOT,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0


def initialize(material):
    if PUBLIC.exists() or material.exists():
        raise RuntimeError('An identity or material directory already exists. Restore it; never rotate automatically.')
    material.mkdir(parents=True, mode=0o700)
    password = secrets.token_urlsafe(48)
    recovery = material / 'store-password.txt'
    recovery.write_text(password)
    recovery.chmod(0o600)
    env = {**os.environ, 'PESTINO_LOCAL_PASSWORD': password}
    with tempfile.TemporaryDirectory(dir=material) as temporary:
        private, cert = Path(temporary)/'key.pem', Path(temporary)/'cert.pem'
        run(['openssl', 'req', '-x509', '-newkey', 'rsa:3072', '-sha256', '-days', '10950',
             '-keyout', str(private), '-out', str(cert), '-passout', 'env:PESTINO_LOCAL_PASSWORD',
             '-subj', '/CN=Pestino Next/O=Pestino/C=IR'], env=env)
        run(['openssl', 'pkcs12', '-export', '-inkey', str(private), '-in', str(cert),
             '-name', ALIAS, '-out', str(material/'release.p12'),
             '-passin', 'env:PESTINO_LOCAL_PASSWORD', '-passout', 'env:PESTINO_LOCAL_PASSWORD'], env=env)
        der = run(['openssl', 'x509', '-in', str(cert), '-outform', 'DER'])
    (material/'release.p12').chmod(0o600)
    identity = {'schema_version': 1, 'status': 'configured', 'package_id': PACKAGE,
                'key_alias': ALIAS, 'certificate_sha256': hashlib.sha256(der).hexdigest(),
                'mode': 'owner-local-signing', 'legacy_install_upgrade_compatible': False}
    PUBLIC.write_text(json.dumps(identity, indent=2)+'\n')
    print('Separate-package public identity initialized. Encrypted key and recovery password remain owner-local, outside Git.')


def sign(material, java, jar):
    identity = json.loads(PUBLIC.read_text())
    if identity['package_id'] != PACKAGE or identity['key_alias'] != ALIAS:
        raise RuntimeError('Wrong identity')
    env = {**os.environ, 'PESTINO_LOCAL_PASSWORD': (material/'store-password.txt').read_text()}
    pem = run(['openssl', 'pkcs12', '-in', str(material/'release.p12'), '-clcerts', '-nokeys',
               '-passin', 'env:PESTINO_LOCAL_PASSWORD'], env=env)
    der = run(['openssl', 'x509', '-outform', 'DER'], input=pem)
    if hashlib.sha256(der).hexdigest() != identity['certificate_sha256']:
        raise RuntimeError('Restored key does not match the pinned certificate; stopped')
    stage = ROOT / 'installers/.next-build'
    build = json.loads((stage/'BUILD.json').read_text())
    if build['source_digest'] != source_digest() or build['package_id'] != PACKAGE:
        raise RuntimeError('Source changed after compilation; rebuild instead of relabeling an APK')
    unsigned = stage/'aligned-unsigned.apk'
    if hashlib.sha256(unsigned.read_bytes()).hexdigest() != build['unsigned_sha256']:
        raise RuntimeError('Unsigned artifact hash mismatch')
    output = ROOT/'installers/next'
    output.mkdir(exist_ok=True)
    version = json.loads((ROOT/'package.json').read_text())['version']
    target = output/f'Pestino-Next-{version}.apk'
    if target.exists():
        raise RuntimeError('Never overwrite an existing delivered APK')
    run([java, '-jar', jar, 'sign', '--ks', str(material/'release.p12'), '--ks-key-alias', ALIAS,
         '--ks-pass', 'env:PESTINO_LOCAL_PASSWORD', '--key-pass', 'env:PESTINO_LOCAL_PASSWORD',
         '--v1-signing-enabled', 'true', '--v2-signing-enabled', 'true', '--v3-signing-enabled', 'true',
         '--v4-signing-enabled', 'false', '--out', str(target), str(unsigned)], env=env)
    verification = run([java, '-jar', jar, 'verify', '--verbose', '--print-certs', str(target)]).decode()
    signer = f"Signer #1 certificate SHA-256 digest: {identity['certificate_sha256']}"
    if signer not in verification or 'Verified using v2 scheme (APK Signature Scheme v2): true' not in verification:
        raise RuntimeError('Final APK signer or signature scheme mismatch')
    (output/'signature-info.txt').write_text(verification)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    (output/(target.name+'.sha256')).write_text(f'{digest}  {target.name}\n')
    record = {**identity, 'version': version, 'version_code': 23, 'apk_name': target.name,
              'apk_sha256': digest, 'source_commit': build['source_commit'], 'source_digest': build['source_digest'],
              'contains_owner_api_keys': False, 'real_phone_tested': False}
    (output/'SIGNING.json').write_text(json.dumps(record, indent=2)+'\n')
    print(f'Created {target.name}, using the pinned owner-local identity; no private key uploaded to CI.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('operation', choices=['initialize', 'digest', 'sign'])
    parser.add_argument('--material-dir', type=Path, default=ROOT/'.private/android-next')
    parser.add_argument('--java', default='java')
    parser.add_argument('--jar')
    args = parser.parse_args()
    try:
        if args.operation == 'initialize':
            initialize(args.material_dir)
        elif args.operation == 'digest':
            print(source_digest())
        else:
            sign(args.material_dir, args.java, args.jar)
    except (OSError, ValueError, KeyError, RuntimeError) as error:
        raise SystemExit(str(error))
