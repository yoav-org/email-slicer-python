import os
import subprocess
import sys

import pytest

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SCRIPT = os.path.join(REPO, "emailSlicer.py")
PROMPT = "Please enter your Email Id:"


def run(stdin):
    return subprocess.run([sys.executable, SCRIPT], input=stdin, capture_output=True,
                          text=True, timeout=20, cwd=REPO)


def lines(p):
    return p.stdout.splitlines()


def test_valid_email():
    p = run("avimax37@gmail.com\n")
    assert p.returncode == 0
    assert lines(p) == [PROMPT, "Your username is:  avimax37", "Your domain is:  gmail.com"]


def test_invalid_no_at():
    p = run("not-an-email\n")
    assert p.returncode == 0
    assert lines(p) == [PROMPT, "Please enter a valid Email Id."]


def test_multiple_at_splits_on_first():
    p = run("a@b@c.com\n")
    assert p.returncode == 0
    assert lines(p) == [PROMPT, "Your username is:  a", "Your domain is:  b@c.com"]


def test_empty_username():
    p = run("@gmail.com\n")
    assert lines(p) == [PROMPT, "Your username is:  ", "Your domain is:  gmail.com"]


def test_empty_domain():
    p = run("user@\n")
    assert lines(p) == [PROMPT, "Your username is:  user", "Your domain is:  "]


def test_only_at():
    p = run("@\n")
    assert lines(p) == [PROMPT, "Your username is:  ", "Your domain is:  "]


def test_whitespace_stripped():
    p = run("   user@example.org \t \n")
    assert lines(p) == [PROMPT, "Your username is:  user", "Your domain is:  example.org"]


def test_blank_line_invalid():
    p = run("   \n")
    assert lines(p) == [PROMPT, "Please enter a valid Email Id."]


def test_import_has_no_side_effects():
    p = subprocess.run([sys.executable, "-c",
                        "import emailSlicer as e;print(e.slice_email('a@b'),e.slice_email('ab'))"],
                       capture_output=True, text=True, timeout=20, cwd=REPO, input="")
    assert p.returncode == 0
    assert p.stdout.strip() == "('a', 'b') None"
