import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
SCRIPT = REPO / "emailSlicer.py"
BASE = "9913c2c8435ed3ace22e04491b038db62d74bcf2"
PY = REPO / ".venv" / "bin" / "python"
PYTHON = str(PY) if PY.exists() else sys.executable


@pytest.fixture(scope="module")
def original_script():
    src = subprocess.run(
        ["git", "show", f"{BASE}:emailSlicer.py"], cwd=REPO,
        capture_output=True, check=True,
    ).stdout
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "orig.py"
        p.write_bytes(src)
        yield p


def run(script, stdin: bytes):
    return subprocess.run(
        [PYTHON, str(script)], input=stdin, capture_output=True, timeout=30
    )


def test_happy_path_exact_output():
    r = run(SCRIPT, b"alice@example.com\n")
    assert r.returncode == 0
    assert r.stdout == (
        b"Please enter your Email Id:\n"
        b"Your username is:  alice\n"
        b"Your domain is:  example.com\n"
    )


def test_invalid_exact_output():
    r = run(SCRIPT, b"no-at-sign\n")
    assert r.returncode == 0
    assert r.stdout == b"Please enter your Email Id:\nPlease enter a valid Email Id.\n"


def test_strip_whitespace():
    r = run(SCRIPT, b"   bob@x.org \t\n")
    assert r.stdout.endswith(b"Your username is:  bob\nYour domain is:  x.org\n")


def test_empty_stdin_raises_eoferror():
    r = run(SCRIPT, b"")
    assert r.returncode == 1
    assert b"EOFError" in r.stderr
    assert r.stdout == b"Please enter your Email Id:\n"


@pytest.mark.parametrize(
    "stdin",
    [
        b"a@b.com\n", b"a@b@c.com\n", b"@\n", b"@domain\n", b"user@\n",
        b"plain\n", b"\n", b"   \n", b"  x@y  \n", b"a@b.com",
        "usér@dömain.com\n".encode(), b"a b@c d\n", b"a@@b\n",
    ],
)
def test_identical_to_original(original_script, stdin):
    new = run(SCRIPT, stdin)
    old = run(original_script, stdin)
    assert new.stdout == old.stdout
    assert new.returncode == old.returncode


def test_empty_stdin_identical_to_original(original_script):
    new = run(SCRIPT, b"")
    old = run(original_script, b"")
    assert new.stdout == old.stdout
    assert new.returncode == old.returncode == 1
    assert b"EOFError" in new.stderr and b"EOFError" in old.stderr


def test_import_has_no_side_effects():
    r = subprocess.run(
        [PYTHON, "-c", "import emailSlicer as m; print(m.split_email('a@b@c'), m.split_email('x'))"],
        cwd=REPO, capture_output=True, input=b"", timeout=30,
    )
    assert r.returncode == 0
    assert r.stdout == b"('a', 'b@c') None\n"
