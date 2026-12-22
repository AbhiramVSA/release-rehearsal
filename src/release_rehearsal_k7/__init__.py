"""A throw-away command for a release rehearsal. `check` exits with the code in REHEARSAL_EXIT."""

import os
import sys
from importlib.metadata import version


def main() -> None:
    name = "release-rehearsal-k7"
    if sys.argv[1:] == ["--version"]:
        print(f"{name} {version(name)}")
        return
    if sys.argv[1:] == ["check"]:
        code = int(os.environ.get("REHEARSAL_EXIT", "0"))
        print(f"{name} {version(name)} check: exit {code}")
        sys.exit(code)
    sys.exit(f"usage: {name} --version | check")
