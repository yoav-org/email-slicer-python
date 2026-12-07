import subprocess, sys, pathlib, tempfile
import pytest

REPO = pathlib.Path(__file__).resolve().parents[3]
NEW = REPO / "emailSlicer.py"


@pytest.fixture(scope="module")
def orig(tmp_path_factory):
    src = subprocess.run(["git", "show", "HEAD~1:emailSlicer.py"], cwd=REPO,
                         capture_output=True, check=True).stdout
    p = tmp_path_factory.mktemp("orig") / "orig_slicer.py"
    p.write_bytes(src)
    return p


def run(script, stdin):
    return subprocess.run([sys.executable, str(script)], input=stdin,
                          capture_output=True, timeout=30)


def test_happy_path():
    r = run(NEW, b"a@b.com\n")
    assert r.returncode == 0
    assert r.stdout == b"Please enter your Email Id:\nYour username is:  a\nYour domain is:  b.com\n"


def test_invalid_input():
    r = run(NEW, b"not-an-email\n")
    assert r.returncode == 0
    assert r.stdout == b"Please enter your Email Id:\nPlease enter a valid Email Id.\n"


def test_empty_stdin_eoferror():
    r = run(NEW, b"")
    assert r.returncode != 0
    assert b"EOFError" in r.stderr
    assert r.stdout == b"Please enter your Email Id:\n"


@pytest.mark.parametrize("stdin", [
    b"a@b.com\n", b"  user.name+tag@sub.example.org  \n", b"x@y@z.com\n", b"@\n",
    b"@domain\n", b"user@\n", b"plain\n", b"\n", b"   \n", b"a@b.com", b"u@d\nsecond\n",
    "üser@dömain.com\n".encode(), b"", b"a@b.com\r\n",
])
def test_byte_identical_to_original(orig, stdin):
    o, n = run(orig, stdin), run(NEW, stdin)
    assert n.stdout == o.stdout
    assert n.returncode == o.returncode
    assert (b"EOFError" in n.stderr) == (b"EOFError" in o.stderr)
