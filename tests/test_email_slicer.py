"""Characterization tests for emailSlicer.py.

Expected outputs were captured from the original script. Subprocess tests
compare stdout byte-for-byte; unit tests exercise ``split_email`` directly.
"""

import subprocess
import sys
from pathlib import Path

import pytest

from emailSlicer import split_email

SCRIPT = Path(__file__).resolve().parent.parent / "emailSlicer.py"
PROMPT = "Please enter your Email Id:\n"
INVALID = "Please enter a valid Email Id.\n"


def run_script(stdin: str) -> subprocess.CompletedProcess[bytes]:
    """Runs the script with the given stdin and captures raw bytes."""
    return subprocess.run(
        [sys.executable, str(SCRIPT)],
        input=stdin.encode(),
        capture_output=True,
        check=False,
    )


@pytest.mark.parametrize(
    ("stdin", "expected"),
    [
        ("a@b.com\n", PROMPT + "Your username is:  a\nYour domain is:  b.com\n"),
        ("a@b.com", PROMPT + "Your username is:  a\nYour domain is:  b.com\n"),
        ("plain\n", PROMPT + INVALID),
        ("\n", PROMPT + INVALID),
        ("a@b@c\n", PROMPT + "Your username is:  a\nYour domain is:  b@c\n"),
        ("  a@b.com  \n", PROMPT + "Your username is:  a\nYour domain is:  b.com\n"),
        ("@b.com\n", PROMPT + "Your username is:  \nYour domain is:  b.com\n"),
        ("a@\n", PROMPT + "Your username is:  a\nYour domain is:  \n"),
        ("@\n", PROMPT + "Your username is:  \nYour domain is:  \n"),
    ],
)
def test_script_stdout_bytes(stdin: str, expected: str) -> None:
    result = run_script(stdin)
    assert result.returncode == 0
    assert result.stdout == expected.encode()


def test_empty_stdin_raises_eof() -> None:
    result = run_script("")
    assert result.returncode == 1
    assert result.stdout == PROMPT.encode()
    assert b"EOFError" in result.stderr


def test_import_has_no_side_effects(capsys: pytest.CaptureFixture[str]) -> None:
    import importlib

    import emailSlicer

    importlib.reload(emailSlicer)
    assert capsys.readouterr().out == ""


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("a@b.com", ("a", "b.com")),
        ("plain", None),
        ("", None),
        ("a@b@c", ("a", "b@c")),
        ("@b.com", ("", "b.com")),
        ("a@", ("a", "")),
        ("@", ("", "")),
    ],
)
def test_split_email(email: str, expected: tuple[str, str] | None) -> None:
    assert split_email(email) == expected
