"""Legacy entry point; kept as a thin shim around :mod:`email_slicer`."""

import sys
from pathlib import Path

try:
    import email_slicer  # noqa: F401
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from email_slicer.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
