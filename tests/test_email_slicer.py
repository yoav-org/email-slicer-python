"""Characterization tests for emailSlicer.py (subprocess byte-for-byte + unit)."""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "emailSlicer.py"
PROMPT = b"Please enter your Email Id:\n"


def run(stdin: bytes) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, str(SCRIPT)], input=stdin, capture_output=True, check=False
    )


@pytest.mark.parametrize(
    ("stdin", "expected"),
    [
        (b"a@b.com\n", PROMPT + b"Your username is:  a\nYour domain is:  b.com\n"),
        (b"  a@b.com  \n", PROMPT + b"Your username is:  a\nYour domain is:  b.com\n"),
        (b"a@b@c\n", PROMPT + b"Your username is:  a\nYour domain is:  b@c\n"),
        (b"@b.com\n", PROMPT + b"Your username is:  \nYour domain is:  b.com\n"),
        (b"a@\n", PROMPT + b"Your username is:  a\nYour domain is:  \n"),
        (b"@\n", PROMPT + b"Your username is:  \nYour domain is:  \n"),
        (b"abc\n", PROMPT + b"Please enter a valid Email Id.\n"),
        (b"\n", PROMPT + b"Please enter a valid Email Id.\n"),
        (b"a@b.com", PROMPT + b"Your username is:  a\nYour domain is:  b.com\n"),
    ],
)
def test_subprocess_output(stdin: bytes, expected: bytes) -> None:
    result = run(stdin)
    assert result.returncode == 0
    assert result.stdout == expected


def test_empty_stdin_raises_eoferror() -> None:
    result = run(b"")
    assert result.returncode != 0
    assert result.stdout == PROMPT.rstrip(b"\n") + b"\n"
    assert b"EOFError" in result.stderr


def test_split_email_unit() -> None:
    from emailSlicer import split_email

    assert split_email("a@b.com") == ("a", "b.com")
    assert split_email("a@b@c") == ("a", "b@c")
    assert split_email("@") == ("", "")
    assert split_email("abc") is None
    assert split_email("") is None
