import os, subprocess, sys, subprocess as sp
import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SCRIPT = os.path.join(ROOT, "emailSlicer.py")


def run(stdin, script=SCRIPT):
    return subprocess.run([sys.executable, script], input=stdin, capture_output=True, text=True, timeout=20)


def test_happy_path():
    r = run("jane.doe@example.com\n")
    assert r.returncode == 0
    assert r.stdout == ("Please enter your Email Id:\nYour username is:  jane.doe\nYour domain is:  example.com\n")


def test_no_at_invalid():
    r = run("not-an-email\n")
    assert r.returncode == 0
    assert r.stdout == "Please enter your Email Id:\nPlease enter a valid Email Id.\n"


def test_split_on_first_at():
    r = run("a@b@c.com\n")
    assert "Your username is:  a\n" in r.stdout
    assert "Your domain is:  b@c.com\n" in r.stdout


def test_whitespace_stripped():
    r = run("   bob@x.org  \n")
    assert "Your username is:  bob\n" in r.stdout and "Your domain is:  x.org\n" in r.stdout


def test_empty_username_and_domain():
    r = run("@\n")
    assert r.stdout == "Please enter your Email Id:\nYour username is:  \nYour domain is:  \n"


def test_parity_with_original(tmp_path):
    orig = tmp_path / "orig.py"
    src = sp.run(["git", "show", "9913c2c:emailSlicer.py"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    orig.write_text(src)
    for inp in ["jane@example.com\n", "noat\n", "a@b@c\n", "@\n", "  x@y  \n", "u@\n", "@d\n", "ünï@çode.com\n"]:
        a, b = run(inp, str(orig)), run(inp)
        assert (a.returncode, a.stdout) == (b.returncode, b.stdout), inp


def test_empty_stdin_eof_matches_original(tmp_path):
    orig = tmp_path / "orig.py"
    orig.write_text(sp.run(["git", "show", "9913c2c:emailSlicer.py"], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
    a, b = run("", str(orig)), run("")
    assert a.returncode == b.returncode != 0
    assert "EOFError" in b.stderr
