import os, subprocess, sys
import pytest

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
NEW = os.path.join(REPO, "emailSlicer.py")


@pytest.fixture(scope="session")
def orig(tmp_path_factory):
    src = subprocess.run(["git", "show", "morph_upstream/ckm-20261210-0827-2126-upstream:emailSlicer.py"], cwd=REPO,
                         capture_output=True, text=True, check=True).stdout
    p = tmp_path_factory.mktemp("orig") / "orig.py"
    p.write_text(src)
    return str(p)


def run(script, stdin):
    return subprocess.run([sys.executable, "-I", script], input=stdin,
                          capture_output=True, text=True, timeout=20)


def check(orig, stdin, expect_out=None, expect_rc=0):
    n, o = run(NEW, stdin), run(orig, stdin)
    assert n.returncode == expect_rc
    assert (n.stdout, n.returncode) == (o.stdout, o.returncode)
    if expect_out is not None:
        assert n.stdout == expect_out
    if expect_rc == 0:
        assert n.stderr == o.stderr
    return n


def test_valid(orig):
    check(orig, "alice@example.com\n",
          "Please enter your Email Id:\nYour username is:  alice\nYour domain is:  example.com\nYour TLD is:  com\n")


def test_no_at(orig):
    check(orig, "alice.example.com\n", "Please enter your Email Id:\nPlease enter a valid Email Id.\n")


def test_whitespace_padded(orig):
    check(orig, "   bob@x.org \t \n",
          "Please enter your Email Id:\nYour username is:  bob\nYour domain is:  x.org\nYour TLD is:  org\n")


def test_multiple_at(orig):
    check(orig, "a@b@c.com\n",
          "Please enter your Email Id:\nPlease enter a valid Email Id.\n")


def test_uppercase_lowercased(orig):
    check(orig, "Alice@Example.COM\n",
          "Please enter your Email Id:\nYour username is:  alice\nYour domain is:  example.com\nYour TLD is:  com\n")


def test_tld_multi_dot(orig):
    check(orig, "u@mail.example.co.uk\n",
          "Please enter your Email Id:\nYour username is:  u\nYour domain is:  mail.example.co.uk\nYour TLD is:  uk\n")


def test_empty(orig):
    check(orig, "\n", "Please enter your Email Id:\nPlease enter a valid Email Id.\n")


def test_eof(orig):
    n, o = run(NEW, ""), run(orig, "")
    assert n.returncode != 0 and n.returncode == o.returncode
    assert n.stdout == o.stdout == "Please enter your Email Id:\n"
    assert "EOFError" in n.stderr and "EOFError" in o.stderr


def test_slice_email_import():
    sys.path.insert(0, REPO)
    import importlib
    m = importlib.import_module("emailSlicer")
    assert m.slice_email("u@d.com") == ("u", "d.com")
    assert m.slice_email("a@b@c") is None
    assert m.slice_email("@") == ("", "")
    assert m.slice_email("nope") is None
    assert m.slice_email("") is None
    assert callable(m.main)
