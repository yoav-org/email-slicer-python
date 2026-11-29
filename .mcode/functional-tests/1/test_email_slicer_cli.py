import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SCRIPT = REPO / "emailSlicer.py"
PROMPT = "Please enter your Email Id:"


def run(stdin):
    return subprocess.run([sys.executable, str(SCRIPT)], input=stdin, capture_output=True,
                          text=True, timeout=30)


def lines(r):
    return r.stdout.splitlines()


def test_valid_email():
    r = run("user@example.com\n")
    assert r.returncode == 0
    assert lines(r) == [PROMPT, "Your username is:  user", "Your domain is:  example.com"]


def test_invalid_email_no_at():
    r = run("userexample.com\n")
    assert r.returncode == 0
    assert lines(r) == [PROMPT, "Please enter a valid Email Id."]


def test_whitespace_padded():
    r = run("   user@example.com \t \n")
    assert r.returncode == 0
    assert lines(r) == [PROMPT, "Your username is:  user", "Your domain is:  example.com"]


def test_whitespace_only_is_invalid():
    r = run("   \n")
    assert r.returncode == 0
    assert lines(r) == [PROMPT, "Please enter a valid Email Id."]


def test_multiple_at_splits_on_first():
    r = run("a@b@c.com\n")
    assert r.returncode == 0
    assert lines(r) == [PROMPT, "Your username is:  a", "Your domain is:  b@c.com"]


def test_empty_username_and_domain_edges():
    r = run("@x.com\n")
    assert lines(r) == [PROMPT, "Your username is:  ", "Your domain is:  x.com"]
    r = run("user@\n")
    assert lines(r) == [PROMPT, "Your username is:  user", "Your domain is:  "]


def test_import_has_no_side_effects_and_slice_email():
    r = subprocess.run(
        [sys.executable, "-c",
         "import emailSlicer as e;print(e.slice_email('a@b@c'), e.slice_email('abc'))"],
        cwd=str(REPO), input="", capture_output=True, text=True, timeout=30)
    assert r.returncode == 0
    assert r.stdout.strip() == "('a', 'b@c') None"
