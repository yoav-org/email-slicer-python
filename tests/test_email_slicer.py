import runpy
import subprocess
import sys
from pathlib import Path

import pytest

import email_slicer
from email_slicer import slice_email

SCRIPT = Path(__file__).resolve().parent.parent / "email_slicer.py"


def run_script(stdin: str) -> str:
    return subprocess.run(
        [sys.executable, str(SCRIPT)],
        input=stdin,
        capture_output=True,
        text=True,
        check=True,
    ).stdout


def test_script_valid_email() -> None:
    assert run_script("avimax37@gmail.com\n") == (
        "Please enter your Email Id:\n"
        "Your username is:  avimax37\n"
        "Your domain is:  gmail.com\n"
    )


def test_script_invalid_email() -> None:
    assert run_script("nope\n") == (
        "Please enter your Email Id:\nPlease enter a valid Email Id.\n"
    )


def test_script_empty_input() -> None:
    assert run_script("\n") == (
        "Please enter your Email Id:\nPlease enter a valid Email Id.\n"
    )


def test_script_strips_whitespace() -> None:
    assert "Your username is:  a\n" in run_script("  a@b.c  \n")


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("avimax37@gmail.com", ("avimax37", "gmail.com")),
        ("a@@b", ("a", "@b")),
        ("a@b@c", ("a", "b@c")),
        ("@x", ("", "x")),
        ("a@", ("a", "")),
        ("@", ("", "")),
        ("plain", None),
        ("", None),
        ("   ", None),
    ],
)
def test_slice_email(email: str, expected: tuple[str, str] | None) -> None:
    assert slice_email(email) == expected


def test_main_valid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "  user@example.com \n")
    email_slicer.main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\n"
        "Your username is:  user\n"
        "Your domain is:  example.com\n"
    )


def test_main_invalid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "   ")
    email_slicer.main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\nPlease enter a valid Email Id.\n"
    )


@pytest.mark.filterwarnings("ignore::RuntimeWarning")
def test_main_guard_runs_main(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "a@b")
    runpy.run_module("email_slicer", run_name="__main__")
    assert "Your domain is:  b\n" in capsys.readouterr().out
