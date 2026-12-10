import json
import subprocess
import sys

import pytest

from email_slicer import __version__
from email_slicer.cli import main


def test_argument(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["avimax37@gmail.com"]) == 0
    out = capsys.readouterr().out
    assert out == "Your username is:  avimax37\nYour domain is:  gmail.com\n"


def test_prompt(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr("builtins.input", lambda: "  avimax37@gmail.com \n")
    assert main([]) == 0
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\n"
        "Your username is:  avimax37\n"
        "Your domain is:  gmail.com\n"
    )


def test_json(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--json", "a+b@x.example.org"]) == 0
    assert json.loads(capsys.readouterr().out) == {"username": "a+b", "domain": "x.example.org"}


def test_json_prompt(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr("builtins.input", lambda: "a@b.com")
    assert main(["--json"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "Please enter your Email Id:"
    assert json.loads(lines[1]) == {"username": "a", "domain": "b.com"}


def test_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_help(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    assert "--json" in capsys.readouterr().out


@pytest.mark.parametrize("bad", ["a@b@c", "@", "nope", "a@b"])
def test_invalid_argument(bad: str, capsys: pytest.CaptureFixture[str]) -> None:
    assert main([bad]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "Please enter a valid Email Id.\n"


def test_invalid_prompt(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "nope")
    assert main([]) == 2
    captured = capsys.readouterr()
    assert captured.out == "Please enter your Email Id:\n"
    assert captured.err == "Please enter a valid Email Id.\n"


def test_eof(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    def raise_eof() -> str:
        raise EOFError

    monkeypatch.setattr("builtins.input", raise_eof)
    assert main([]) == 2
    assert capsys.readouterr().err == "Please enter a valid Email Id.\n"


def test_subprocess_smoke() -> None:
    proc = subprocess.run(
        [sys.executable, "-m", "email_slicer", "avimax37@gmail.com"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0
    assert proc.stdout == "Your username is:  avimax37\nYour domain is:  gmail.com\n"
    bad = subprocess.run(
        [sys.executable, "-m", "email_slicer", "a@b@c"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert bad.returncode == 2
    assert bad.stderr == "Please enter a valid Email Id.\n"
