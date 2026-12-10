import os, shutil, subprocess, sys
import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
PROMPT = "Please enter your Email Id:\n"


def run(stdin):
    p = subprocess.run([sys.executable, os.path.join(ROOT, "emailSlicer.py")],
                       input=stdin, capture_output=True, text=True, timeout=30)
    return p


def test_valid_email():
    p = run("user@example.com\n")
    assert p.returncode == 0
    assert p.stdout == PROMPT + "Your username is:  user\nYour domain is:  example.com\n"


def test_invalid_email():
    p = run("not-an-email\n")
    assert p.returncode == 0
    assert p.stdout == PROMPT + "Please enter a valid Email Id.\n"


def test_whitespace_stripped():
    p = run("   user@example.com \t \n")
    assert p.stdout == PROMPT + "Your username is:  user\nYour domain is:  example.com\n"


def test_first_at_split():
    p = run("a@b@c.com\n")
    assert p.stdout == PROMPT + "Your username is:  a\nYour domain is:  b@c.com\n"


def test_empty_username_edge():
    p = run("@x.com\n")
    assert p.stdout == PROMPT + "Your username is:  \nYour domain is:  x.com\n"


def test_whitespace_only_invalid():
    p = run("   \n")
    assert p.stdout == PROMPT + "Please enter a valid Email Id.\n"


def test_console_script():
    exe = shutil.which("email-slicer", path=os.path.dirname(sys.executable) + os.pathsep + os.environ.get("PATH", ""))
    if exe is None:
        pytest.fail("email-slicer console script not installed")
    p = subprocess.run([exe], input="u@d.org\n", capture_output=True, text=True, timeout=30)
    assert p.returncode == 0
    assert p.stdout == PROMPT + "Your username is:  u\nYour domain is:  d.org\n"
