#!/usr/bin/env bash
# The emulator action runs each script input line in a separate shell. Keep
# stateful logging and exit-code handling together in this one Bash process.
set +e
bash -x tools/check-next-install.sh > native-next-test.log 2>&1
result=$?
cat native-next-test.log
if [ "$result" -ne 0 ]; then
  python3 - <<'PY'
from pathlib import Path
text = Path('native-next-test.log').read_text()[-10000:]
print('::error title=Separate-package install diagnostics::'+text.replace('%','%25').replace('\r','%0D').replace('\n','%0A'))
PY
fi
exit "$result"
