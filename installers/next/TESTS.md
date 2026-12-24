# Verified separate installer

- APK: Pestino-Next-0.9.0.apk (8,552,522 bytes).
- Android package: ir.pestino.app.next; launcher label: پستینو نو.
- Native verification run: https://github.com/zehnyarai/Zehnyar/actions/runs/51655548867
- Android emulator API 24: signature, installation beside archived 0.8.1, rendered current Persian UI, same-APK replacement and sandbox ID checks passed.
- Android emulator API 35: same checks passed.
- API 35 test-harness parsing was corrected for `appId` versus older `userId` dumpsys output. The signed APK bytes were not changed during test fixes.
- Runtime/build inputs remain identical to the recorded source commit in SIGNING.json; test/workflow-only changes do not imply rebuilding or relabeling the application.
- No real phone, owner API key, account quota, data migration, agronomic accuracy or iPhone installation certification.
- Keep the old phone application. This is a separate installation, not an in-place update; data, credits and provider keys do not automatically migrate.
- Keep the owner's encrypted signing backup and recovery file securely OFFLINE. Neither is in this repository, APK or CI logs.
