import pytest

from email_slicer.cli import main


def run(monkeypatch, capsys, text):
    monkeypatch.setattr("builtins.input", lambda: text)
    main()
    return capsys.readouterr().out


def test_normal(monkeypatch, capsys):
    out = run(monkeypatch, capsys, "avimax37@gmail.com")
    assert out == (
        "Please enter your Email Id:\n"
        "Your username is:  avimax37\n"
        "Your domain is:  gmail.com\n"
    )


def test_no_at(monkeypatch, capsys):
    out = run(monkeypatch, capsys, "nope")
    assert out == "Please enter your Email Id:\nPlease enter a valid Email Id.\n"


def test_multiple_at(monkeypatch, capsys):
    out = run(monkeypatch, capsys, "a@b@c")
    assert "Your username is:  a\n" in out
    assert "Your domain is:  b@c\n" in out


def test_empty_username(monkeypatch, capsys):
    out = run(monkeypatch, capsys, "@x.com")
    assert "Your username is:  \n" in out
    assert "Your domain is:  x.com\n" in out


def test_empty_domain(monkeypatch, capsys):
    out = run(monkeypatch, capsys, "me@")
    assert "Your username is:  me\n" in out
    assert "Your domain is:  \n" in out


def test_whitespace_stripped(monkeypatch, capsys):
    out = run(monkeypatch, capsys, "   me@x.com \t")
    assert "Your username is:  me\n" in out
    assert "Your domain is:  x.com\n" in out


@pytest.mark.parametrize("text", ["", "   "])
def test_blank_is_invalid(monkeypatch, capsys, text):
    out = run(monkeypatch, capsys, text)
    assert out.endswith("Please enter a valid Email Id.\n")
