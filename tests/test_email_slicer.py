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


@pytest.mark.parametrize(
    ("user_input", "expected_output"),
    [
        (
            "avimax37@gmail.com",
            "Please enter your Email Id:\n"
            "Your username is:  avimax37\n"
            "Your domain is:  gmail.com\n",
        ),
        (
            "not-an-email",
            "Please enter your Email Id:\nPlease enter a valid Email Id.\n",
        ),
        (
            "  a@b.com \t",
            "Please enter your Email Id:\n"
            "Your username is:  a\n"
            "Your domain is:  b.com\n",
        ),
    ],
    ids=["valid", "invalid", "strips_whitespace"],
)
def test_main_output(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    user_input: str,
    expected_output: str,
) -> None:
    monkeypatch.setattr("builtins.input", lambda: user_input)
    main()
    assert capsys.readouterr().out == expected_output


def test_import_has_no_side_effects(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def fail() -> str:
        raise AssertionError("input() called on import")

    monkeypatch.setattr("builtins.input", fail)
    sys.modules.pop("emailSlicer", None)
    importlib.import_module("emailSlicer")
    assert capsys.readouterr().out == ""
