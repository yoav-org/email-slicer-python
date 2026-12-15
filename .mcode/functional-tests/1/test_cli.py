import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
PROMPT = "Please enter your Email Id:"
INVALID = "Please enter a valid Email Id."


def run_cli(stdin: str):
    return subprocess.run(
        [sys.executable, "emailSlicer.py"],
        input=stdin, capture_output=True, text=True, cwd=REPO, timeout=30,
    )


def test_valid_email():
    r = run_cli("jane.doe@example.com\n")
    assert r.returncode == 0
    assert r.stdout.splitlines() == [
        PROMPT,
        "Your username is:  jane.doe",
        "Your domain is:  example.com",
    ]


def test_valid_email_surrounding_whitespace_stripped():
    r = run_cli("  a@b.co  \n")
    assert r.returncode == 0
    assert "Your username is:  a" in r.stdout
    assert "Your domain is:  b.co" in r.stdout


INVALID_INPUTS = {
    "empty": "",
    "no_domain": "a@",
    "no_local": "@b.com",
    "double_at": "a@@b.com",
    "space": "a b@c.com",
    "no_dot": "a@b",
    "hyphen_start": "a@-b.com",
    "hyphen_end": "a@b-.com",
    "empty_label": "a@b..com",
    "leading_dot": "a@.com",
    "long_local": "a" * 65 + "@b.com",
    "long_label": "a@" + "b" * 64 + ".com",
    "long_domain": "a@" + ".".join(["b" * 60] * 5) + ".com",
}


@pytest.mark.parametrize("value", INVALID_INPUTS.values(), ids=INVALID_INPUTS.keys())
def test_invalid(value):
    r = run_cli(value + "\n")
    assert r.returncode == 0
    assert r.stdout.splitlines() == [PROMPT, INVALID]


def test_boundary_valid_lengths():
    local = "a" * 64
    label = "b" * 63
    r = run_cli(f"{local}@{label}.com\n")
    assert f"Your username is:  {local}" in r.stdout
    assert f"Your domain is:  {label}.com" in r.stdout
