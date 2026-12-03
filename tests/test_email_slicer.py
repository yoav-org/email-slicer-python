"""Unit tests for emailSlicer."""

import subprocess
import sys
from pathlib import Path

import pytest

from emailSlicer import is_valid_email, main, slice_email

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("avimax37@gmail.com", ("avimax37", "gmail.com")),
        ("a@b@c", ("a", "b@c")),
        ("@domain.com", ("", "domain.com")),
        ("user@", ("user", "")),
        ("@", ("", "")),
    ],
)
def test_slice_email(email: str, expected: tuple[str, str]) -> None:
    """slice_email splits on the first @."""
    assert slice_email(email) == expected


def test_slice_email_without_at_raises() -> None:
    """slice_email raises ValueError when @ is missing."""
    with pytest.raises(ValueError):
        slice_email("nope")


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("avimax37@gmail.com", True),
        ("a@b@c", True),
        ("@x", True),
        ("x@", True),
        ("", False),
        ("plain", False),
    ],
)
def test_is_valid_email(email: str, expected: bool) -> None:
    """is_valid_email is true iff @ is present."""
    assert is_valid_email(email) is expected


def test_main_valid(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    """Verify main prints username and domain for a valid email."""
    monkeypatch.setattr("builtins.input", lambda: "  avimax37@gmail.com  ")
    main()
    out = capsys.readouterr().out
    assert out == (
        "Please enter your Email Id:\n"
        "Your username is:  avimax37\n"
        "Your domain is:  gmail.com\n"
    )


@pytest.mark.parametrize("value", ["", "no-at-sign"])
def test_main_invalid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], value: str
) -> None:
    """Verify main prints the warning for an email without @."""
    monkeypatch.setattr("builtins.input", lambda: value)
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\nPlease enter a valid Email Id.\n"
    )


def test_script_parity() -> None:
    """Running the script matches the original output on the README sample."""
    result = subprocess.run(
        [sys.executable, str(ROOT / "emailSlicer.py")],
        input="avimax37@gmail.com\n",
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout == (
        "Please enter your Email Id:\nYour username is:  avimax37\nYour domain is:  gmail.com\n"
    )
