import os
import subprocess
import sys

import pytest

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
INVALID = "Please enter a valid Email Id."


def run_cli(stdin):
    return subprocess.run(
        [sys.executable, "emailSlicer.py"], cwd=REPO, input=stdin,
        capture_output=True, text=True, timeout=15,
    )


VALID = [
    ("a@b.co\n", "a", "b.co"),
    ("john.doe+tag@example.com\n", "john.doe+tag", "example.com"),
    ("user@mail.sub.example.org\n", "user", "mail.sub.example.org"),
    ("  padded@example.com  \n", "padded", "example.com"),
]


@pytest.mark.parametrize("stdin,user,domain", VALID)
def test_valid(stdin, user, domain):
    r = run_cli(stdin)
    assert r.returncode == 0, r.stderr
    assert f"Your username is:  {user}\n" in r.stdout
    assert f"Your domain is:  {domain}\n" in r.stdout


INVALID_INPUTS = [
    "no-at-sign\n", "a@@b.com\n", "a@b@c.com\n", "@b.com\n", "a@\n",
    "a@nodot\n", "a@.com\n", "a@b.\n", "a@b..com\n", "a b@c.com\n", "\n",
]


@pytest.mark.parametrize("stdin", INVALID_INPUTS)
def test_invalid(stdin):
    r = run_cli(stdin)
    assert r.returncode == 1
    assert INVALID in r.stdout
    assert "Your username is" not in r.stdout
