import pytest

from emailSlicer import main, slice_email


def test_valid_address() -> None:
    assert slice_email("avimax37@gmail.com") == ("avimax37", "gmail.com")


def test_missing_at_returns_none() -> None:
    assert slice_email("avimax37.gmail.com") is None


def test_multiple_at_splits_on_first() -> None:
    assert slice_email("a@b@c.com") == ("a", "b@c.com")


def test_empty_input_returns_none() -> None:
    assert slice_email("") is None


def test_empty_username_and_domain_preserved() -> None:
    assert slice_email("@") == ("", "")
    assert slice_email("@example.com") == ("", "example.com")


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


def test_main_invalid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "not-an-email")
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\nPlease enter a valid Email Id.\n"
    )
