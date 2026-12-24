"""Separate-package signing safeguards; synthetic test keys, never owner material."""
import hashlib
import json
import os
from pathlib import Path
import subprocess

import pytest
from tools import next_signing as signing


def test_next_identity_is_different_from_archived_package_without_rotating_legacy_identity():
    next_ = json.loads((signing.ROOT/'android/next-signing-identity.json').read_text())
    legacy = json.loads((signing.ROOT/'android/signing-identity.json').read_text())
    assert next_['package_id'] == 'ir.pestino.app.next'
    assert legacy['package_id'] == 'ir.pestino.app'
    assert next_['status'] == 'configured' and len(next_['certificate_sha256']) == 64
    assert not next_['legacy_install_upgrade_compatible']
    assert next_['mode'] == 'owner-local-signing'


def test_backup_can_restore_same_certificate_and_initialization_never_overwrites(tmp_path, monkeypatch):
    public = tmp_path/'public.json'
    monkeypatch.setattr(signing, 'PUBLIC', public)
    material = tmp_path/'material'
    signing.initialize(material)
    identity = json.loads(public.read_text())
    before = (material/'release.p12').read_bytes()
    env = {**os.environ, 'TEST_SIGNING_PASSWORD': (material/'store-password.txt').read_text()}
    pem = subprocess.check_output(['openssl', 'pkcs12', '-in', str(material/'release.p12'), '-clcerts', '-nokeys', '-passin', 'env:TEST_SIGNING_PASSWORD'], env=env)
    der = subprocess.check_output(['openssl', 'x509', '-outform', 'DER'], input=pem)
    assert hashlib.sha256(der).hexdigest() == identity['certificate_sha256']
    with pytest.raises(RuntimeError, match='never rotate'):
        signing.initialize(material)
    assert (material/'release.p12').read_bytes() == before
    assert (material/'store-password.txt').stat().st_mode & 0o077 == 0
    assert (material/'release.p12').stat().st_mode & 0o077 == 0
    assert b'PRIVATE KEY' not in public.read_bytes()


def test_side_by_side_build_and_emulator_checks_do_not_clear_or_uninstall_owner_data():
    gradle = (signing.ROOT/'android/app/build.gradle').read_text()
    script = (signing.ROOT/'tools/check-next-install.sh').read_text()
    workflow = (signing.ROOT/'.github/workflows/pestino-next.yml').read_text()
    assert 'pestinoNext' in gradle and 'ir.pestino.app.next' in gradle
    assert 'Refusing a real phone' in script
    assert 'pm clear' not in script and 'adb uninstall' not in script
    assert 'pestinoNext=true' in workflow
    assert 'secrets.PESTINO_ANDROID' not in workflow
    assert 'apksigner.jar' in workflow and 'source_digest' in workflow
    assert 'store-password' not in workflow and 'release.p12' not in workflow


def test_test_harness_changes_do_not_relabel_or_rebuild_unchanged_compiled_inputs(monkeypatch):
    from types import SimpleNamespace
    calls = []
    def success(args, **kwargs):
        calls.append(args)
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(signing.subprocess, 'run', success)
    assert signing.build_inputs_unchanged({'source_commit': 'a'*40})
    diff = calls[-1]
    assert diff[:3] == ['git', 'diff', '--quiet']
    assert 'src' in diff and 'public' in diff and 'android' in diff
    assert 'package-lock.json' in diff and 'tools/build-standalone.mjs' in diff
    assert '.github' not in diff
    assert not signing.build_inputs_unchanged({'source_commit': '--unsafe-ref'})


def test_changed_runtime_input_or_unrelated_source_revision_blocks_reuse(monkeypatch):
    from types import SimpleNamespace
    def changed(args, **kwargs):
        return SimpleNamespace(returncode=1 if args[1]=='diff' else 0)
    monkeypatch.setattr(signing.subprocess, 'run', changed)
    assert not signing.build_inputs_unchanged({'source_commit':'a'*40})
    monkeypatch.setattr(signing.subprocess, 'run', lambda *a, **kw: SimpleNamespace(returncode=1))
    assert not signing.build_inputs_unchanged({'source_commit':'a'*40})


@pytest.mark.parametrize('text', ['  userId=10079 gids=[3003]\n', '  appId=10079\n', '\r\n    appId=10079\r\n'])
def test_application_id_field_changed_between_android_7_and_android_15(text):
    from tools.next_package_uid import package_uid
    assert package_uid(text) == '10079'


def test_missing_package_identity_is_not_a_passing_installation_check():
    from tools.next_package_uid import package_uid
    with pytest.raises(ValueError):
        package_uid('Unable to find package: ir.pestino.app.next')
