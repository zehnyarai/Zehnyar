"""Read the application sandbox ID on fresh single-user CI emulators.

Android 15 calls the dumpsys field appId; older images call it userId.
Neither a missing field nor an unrecognized dump may be treated as a passing check.
"""
import re
import sys


def package_uid(text):
    match = re.search(r'^\s*(?:userId|appId)=(\d+)\b', text, re.MULTILINE)
    if not match:
        raise ValueError('Package application ID missing in emulator dump')
    return match.group(1)


if __name__ == '__main__':
    try:
        print(package_uid(sys.stdin.read()))
    except ValueError as error:
        raise SystemExit(str(error))
