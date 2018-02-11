"""Entry-point module."""

from __future__ import annotations

import sys

from . import __version__


def main() -> int:
    if "--version" in sys.argv:
        print(__version__)
        return 0
    print("usage: see README")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
