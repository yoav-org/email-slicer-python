"""Characterization tests for emailSlicer.py.

Expected outputs were captured from the original untyped script and are
compared byte-for-byte via subprocess.
"""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "emailSlicer.py"
PROMPT = "Please enter your Email Id:\n"


def run_script(stdin: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT)],
        input=stdin,
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.mark.parametrize(
    ("stdin", "expected"),
    [
        ("a@b.com\n", PROMPT + "Your username is:  a\nYour domain is:  b.com\n"),
        ("a@b.com", PROMPT + "Your username is:  a\nYour domain is:  b.com\n"),
        ("plain\n", PROMPT + "Please enter a valid Email Id.\n"),
        ("\n", PROMPT + "Please enter a valid Email Id.\n"),
        ("a@b@c.com\n", PROMPT + "Your username is:  a\nYour domain is:  b@c.com\n"),
        ("  a@b.com  \n", PROMPT + "Your username is:  a\nYour domain is:  b.com\n"),
        ("@b.com\n", PROMPT + "Your username is:  \nYour domain is:  b.com\n"),
        ("a@\n", PROMPT + "Your username is:  a\nYour domain is:  \n"),
        ("@\n", PROMPT + "Your username is:  \nYour domain is:  \n"),
    ],
)
def test_stdout_byte_for_byte(stdin: str, expected: str) -> None:
    result = run_script(stdin)
    assert result.returncode == 0
    assert result.stdout == expected


def test_empty_stdin_raises_eof() -> None:
    result = run_script("")
    assert result.returncode == 1
    assert result.stdout == PROMPT
    assert "EOFError" in result.stderr


def test_import_has_no_side_effects() -> None:
    result = subprocess.run(
        [sys.executable, "-c", "import emailSlicer"],
        input="",
        capture_output=True,
        text=True,
        cwd=SCRIPT.parent,
        check=False,
    )
    assert result.returncode == 0
    assert result.stdout == ""


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("a@b.com", ("a", "b.com")),
        ("a@b@c.com", ("a", "b@c.com")),
        ("@b.com", ("", "b.com")),
        ("a@", ("a", "")),
        ("@", ("", "")),
        ("plain", None),
        ("", None),
    ],
)
def test_split_email(email: str, expected: tuple[str, str] | None) -> None:
    from emailSlicer import split_email

    assert split_email(email) == expected
