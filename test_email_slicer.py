"""Tests for emailSlicer."""

import pytest

from emailSlicer import is_valid_email, main, slice_email


def test_valid_email() -> None:
    assert is_valid_email("avimax37@gmail.com")
    assert slice_email("avimax37@gmail.com") == ("avimax37", "gmail.com")


def test_no_at() -> None:
    assert not is_valid_email("avimax37gmail.com")
    assert slice_email("avimax37gmail.com") is None


def test_multiple_at_splits_at_first() -> None:
    assert slice_email("a@b@c.com") == ("a", "b@c.com")


def test_main_valid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "  avimax37@gmail.com ")
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\n"
        "Your username is:  avimax37\n"
        "Your domain is:  gmail.com\n"
    )


def test_main_invalid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "nope")
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\nPlease enter a valid Email Id.\n"
    )
