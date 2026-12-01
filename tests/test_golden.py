import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
ORIGINAL = ROOT / "emailSlicer.py"

CASES = [
    "avimax37@gmail.com\n",
    "no-at-sign\n",
    "a@b@c.com\n",
    "@gmail.com\n",
    "user@\n",
    "  spaced@example.org  \n",
    "\n",
]


def _run(args, stdin):
    return subprocess.run(args, input=stdin, capture_output=True, text=True, check=False)


@pytest.mark.parametrize("stdin", CASES)
def test_cli_matches_original(stdin):
    original = _run([sys.executable, str(ORIGINAL)], stdin)
    new = _run([sys.executable, "-m", "email_slicer"], stdin)
    assert new.stdout == original.stdout
    assert new.returncode == original.returncode == 0
