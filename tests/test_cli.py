import runpy
import subprocess
import sys

import pytest

from email_slicer.cli import main


def test_valid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: " avimax37@gmail.com ")
    assert main() == 0
    out = capsys.readouterr().out
    assert out == (
        "Please enter your Email Id:\n"
        "Your username is:  avimax37\n"
        "Your domain is:  gmail.com\n"
    )


@pytest.mark.parametrize("value", ["nope", "a@", "a@@b.com", ""])
def test_invalid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], value: str
) -> None:
    monkeypatch.setattr("builtins.input", lambda: value)
    assert main() != 0
    assert capsys.readouterr().out.endswith("Please enter a valid Email Id.\n")


def test_eof(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def raise_eof() -> str:
        raise EOFError

    monkeypatch.setattr("builtins.input", raise_eof)
    assert main() != 0
    assert "Please enter a valid Email Id." in capsys.readouterr().out


def test_module_entry(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "a@b.com")
    sys.modules.pop("email_slicer.__main__", None)
    with pytest.raises(SystemExit) as exc:
        runpy.run_module("email_slicer", run_name="__main__")
    assert exc.value.code == 0
    assert "Your domain is:  b.com" in capsys.readouterr().out


def test_subprocess_invalid() -> None:
    proc = subprocess.run(
        [sys.executable, "-m", "email_slicer"],
        input="bad\n",
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 1
    assert "Please enter a valid Email Id." in proc.stdout
