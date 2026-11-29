import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[3] / "emailSlicer.py"


def run(stdin):
    return subprocess.run([sys.executable, str(SCRIPT)], input=stdin,
                          capture_output=True, text=True, timeout=30)


def test_valid_email():
    r = run("avimax37@gmail.com\n")
    assert r.returncode == 0
    assert r.stdout == ("Please enter your Email Id:\n"
                        "Your username is:  avimax37\n"
                        "Your domain is:  gmail.com\n")


def test_no_at():
    r = run("avimax37gmail.com\n")
    assert r.returncode == 0
    assert r.stdout == "Please enter your Email Id:\nPlease enter a valid Email Id.\n"


def test_multiple_at_splits_at_first():
    r = run("a@b@c.com\n")
    assert r.returncode == 0
    assert "Your username is:  a\n" in r.stdout
    assert "Your domain is:  b@c.com\n" in r.stdout


def test_whitespace_padded():
    r = run("   avimax37@gmail.com \t \n")
    assert r.returncode == 0
    assert "Your username is:  avimax37\n" in r.stdout
    assert "Your domain is:  gmail.com\n" in r.stdout
