import pytest

from emailSlicer import main, slice_email


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("avimax37@gmail.com", ("avimax37", "gmail.com")),
        ("user@mail.example.co.uk", ("user", "mail.example.co.uk")),
        ("noatsign", None),
        ("", None),
        ("@", ("", "")),
        ("@domain.com", ("", "domain.com")),
        ("user@", ("user", "")),
        ("a@b@c.com", ("a", "b@c.com")),
        ("user+tag@gmail.com", ("user+tag", "gmail.com")),
    ],
)
def test_slice_email(email: str, expected: tuple[str, str] | None) -> None:
    assert slice_email(email) == expected


def _run_main(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], text: str
) -> str:
    monkeypatch.setattr("builtins.input", lambda: text)
    main()
    return capsys.readouterr().out


def test_main_valid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    out = _run_main(monkeypatch, capsys, "avimax37@gmail.com")
    assert out == (
        "Please enter your Email Id:\n"
        "Your username is:  avimax37\n"
        "Your domain is:  gmail.com\n"
    )


def test_main_invalid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    out = _run_main(monkeypatch, capsys, "not-an-email")
    assert out == "Please enter your Email Id:\nPlease enter a valid Email Id.\n"


def test_main_strips_whitespace(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    out = _run_main(monkeypatch, capsys, "   user@example.com \t")
    assert "Your username is:  user\n" in out
    assert "Your domain is:  example.com\n" in out


def test_main_whitespace_only_is_invalid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    out = _run_main(monkeypatch, capsys, "   ")
    assert out.endswith("Please enter a valid Email Id.\n")
