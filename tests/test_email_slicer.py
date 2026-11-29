import importlib
import sys

import pytest

from emailSlicer import main, slice_email


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("a@b.com", ("a", "b.com")),
        ("a@b@c.com", ("a", "b@c.com")),
        ("@domain", ("", "domain")),
        ("user@", ("user", "")),
        ("no-at-sign", None),
        ("", None),
    ],
)
def test_slice_email(email: str, expected: tuple[str, str] | None) -> None:
    assert slice_email(email) == expected


def test_main_valid_email(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "avimax37@gmail.com")
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\n"
        "Your username is:  avimax37\n"
        "Your domain is:  gmail.com\n"
    )


def test_main_invalid_email(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "not-an-email")
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\nPlease enter a valid Email Id.\n"
    )


def test_main_strips_whitespace(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "  a@b.com \t")
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\n"
        "Your username is:  a\n"
        "Your domain is:  b.com\n"
    )


def test_import_has_no_side_effects(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def fail() -> str:
        raise AssertionError("input() called on import")

    monkeypatch.setattr("builtins.input", fail)
    sys.modules.pop("emailSlicer", None)
    importlib.import_module("emailSlicer")
    assert capsys.readouterr().out == ""
