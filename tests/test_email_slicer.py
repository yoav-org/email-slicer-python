"""Tests for emailSlicer."""

import runpy

import pytest

from emailSlicer import (
    EmailParts,
    InvalidEmailError,
    main,
    slice_email,
    validate_email,
)


@pytest.mark.parametrize(
    ("email", "username", "domain"),
    [
        ("avimax37@gmail.com", "avimax37", "gmail.com"),
        ("a.b+c@sub.example.co.uk", "a.b+c", "sub.example.co.uk"),
        ("x@a-b.com", "x", "a-b.com"),
        ("a" * 64 + "@example.com", "a" * 64, "example.com"),
    ],
)
def test_slice_email_valid(email: str, username: str, domain: str) -> None:
    assert slice_email(email) == EmailParts(username, domain)
    validate_email(email)


@pytest.mark.parametrize(
    "email",
    [
        "",
        "a@",
        "@b",
        "a@@b",
        "a b@c.com",
        "a@b",
        "plain",
        "a@b..com",
        "a@.b.com",
        "a@b.com.",
        "a@-b.com",
        "a@b-.com",
        "a@b.-c.com",
        "a" * 65 + "@example.com",
        "a@" + "b" * 64 + ".com",
        "a@" + ".".join(["b" * 60] * 5),
    ],
)
def test_slice_email_invalid(email: str) -> None:
    with pytest.raises(InvalidEmailError):
        slice_email(email)


def test_main_valid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "  avimax37@gmail.com  ")
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\n"
        "Your username is:  avimax37\n"
        "Your domain is:  gmail.com\n"
    )


@pytest.mark.parametrize("email", ["", "no-at-sign", "a@b", "a@@b"])
def test_main_invalid(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    email: str,
) -> None:
    monkeypatch.setattr("builtins.input", lambda: email)
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\nPlease enter a valid Email Id.\n"
    )


def test_module_runs_as_script(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "avimax37@gmail.com")
    runpy.run_module("emailSlicer", run_name="__main__")
    assert "Your username is:  avimax37" in capsys.readouterr().out
