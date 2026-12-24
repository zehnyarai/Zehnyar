#!/usr/bin/env bash
# Only ephemeral GitHub-hosted emulators. Never uninstall/clear a user's package.
set -euo pipefail
[[ "${GITHUB_ACTIONS:-}" == "true" ]] || { echo 'Emulator-only test'; exit 1; }
[[ "$(adb shell getprop ro.kernel.qemu | tr -d '\r')" == "1" ]] || { echo 'Refusing a real phone'; exit 1; }
[[ "$(adb shell am get-current-user | tr -d '\r')" == "0" ]] || { echo 'Single-user CI emulator required'; exit 1; }
version="$(python3 -c 'import json; print(json.load(open("package.json"))["version"])')"
apk="installers/next/Pestino-Next-$version.apk"
package=ir.pestino.app.next
activity=ir.pestino.app.MainActivity
mkdir -p native-next-output
# Install the archived package only into this empty disposable emulator.
adb install --no-streaming installers/Pestino-0.8.1.apk
old_uid="$(adb shell dumpsys package ir.pestino.app | python3 tools/next_package_uid.py)"
test -n "$old_uid"
adb install --no-streaming "$apk"
adb shell pm path ir.pestino.app | grep -q package:
adb shell pm path "$package" | grep -q package:
new_uid="$(adb shell dumpsys package "$package" | python3 tools/next_package_uid.py)"
test -n "$new_uid"
test "$old_uid" != "$new_uid"
adb logcat -c
adb shell am start -W -n "$package/$activity" | tee native-next-output/launch.txt
grep -q 'Status: ok' native-next-output/launch.txt
rendered=0
for attempt in {1..30}; do
  adb shell uiautomator dump /sdcard/pestino-next-launch.xml >/dev/null 2>&1 || true
  adb pull /sdcard/pestino-next-launch.xml native-next-output/launch-ui.xml >/dev/null 2>&1 || true
  if python3 - <<'PY'
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
try:
    root = ET.fromstring(Path('native-next-output/launch-ui.xml').read_text())
    text = ' '.join(n.get('text', '') + ' ' + n.get('content-desc', '') for n in root.iter())
    sys.exit(0 if 'دستیار هوشمند باغداران پسته' in text and 'ثبت و بررسی عکس' in text else 1)
except (OSError, ET.ParseError):
    sys.exit(1)
PY
  then rendered=1; break; fi
  sleep 3
done
adb exec-out screencap -p > native-next-output/launch.png
if [[ "$rendered" != "1" ]]; then
  adb logcat -d | grep -E 'Capacitor/Console|chromium|AndroidRuntime' | tail -60 || true
  echo '::error::Next APK did not render the current Persian dashboard'
  exit 1
fi
if adb logcat -d -b crash | grep -q "Process: $package"; then exit 1; fi
# Verify a same-certificate package replacement, without claiming actual owner-key migration.
adb shell am force-stop "$package"
adb install --no-streaming -r "$apk"
test "$new_uid" = "$(adb shell dumpsys package "$package" | python3 tools/next_package_uid.py)"
test "$old_uid" = "$(adb shell dumpsys package ir.pestino.app | python3 tools/next_package_uid.py)"
adb shell am start -W -n "$package/$activity" | grep -q 'Status: ok'
echo 'Old and new packages coexist with distinct UIDs; new UI rendered; same-APK replacement retained UID. No real phone/data/key migration test.' | tee native-next-output/result.txt
