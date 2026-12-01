"""Check an installed mytool wheel the way a user would use it.

Run it with the Python of the environment the wheel was installed into:

    python tests/smoke_test.py --version 1.2.3

It checks that `mytool` on PATH is the binary from this environment and that
it reports the expected version. TODO: add a real use of the tool.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import sysconfig
from pathlib import Path

WINDOWS = sys.platform == "win32"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", required=True, help="wheel version")
    args = parser.parse_args()

    scripts = Path(sysconfig.get_path("scripts"))
    expected = scripts / ("mytool.exe" if WINDOWS else "mytool")
    found = shutil.which("mytool", path=str(scripts) + os.pathsep + os.environ["PATH"])
    if (
        not expected.is_file()
        or found is None
        or Path(found).resolve() != expected.resolve()
    ):
        raise SystemExit(f"mytool is not installed in {scripts} (found {found})")

    output = subprocess.run(
        [str(expected), "--version"], capture_output=True, text=True, check=True
    ).stdout
    print(output.strip())
    # A .postN wheel ships the same upstream version.
    upstream = args.version.split(".post")[0]
    if not re.search(rf"(?<![\d.]){re.escape(upstream)}(?![\d.])", output):
        raise SystemExit(f"expected mytool {upstream}")

    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
