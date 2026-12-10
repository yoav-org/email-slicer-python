"""Compare the new CLI's prompt mode against the original script's output."""

import io
import subprocess
import sys
from pathlib import Path

import pytest

from email_slicer.cli import main

LEGACY_SOURCE = '''print("Please enter your Email Id:")
email = input().strip()

if email.find("@") != -1:
    username = email[:email.index("@")]     # username value = from 0 to index < @
    domain = email[email.index("@") + 1:]   # domain value = from index > @ to end
    print("Your username is: ", username)
    print("Your domain is: ", domain)
else:
    print("Please enter a valid Email Id.")

# if email contains @ then valid email id otherwise invalid email id
'''

VALID_INPUTS = [
    "avimax37@gmail.com",
    "  avimax37@gmail.com  ",
    "user+tag@example.com",
    "first.last@mail.example.co.uk",
    "a@b.io",
]


@pytest.fixture
def legacy_script(tmp_path: Path) -> Path:
    path = tmp_path / "legacy.py"
    path.write_text(LEGACY_SOURCE)
    return path


@pytest.mark.parametrize("email", VALID_INPUTS)
def test_parity(
    email: str,
    legacy_script: Path,
    monkeypatch: pytest.MonkeyPatch,
    capfd: pytest.CaptureFixture[str],
) -> None:
    legacy = subprocess.run(
        [sys.executable, str(legacy_script)],
        input=(email + "\n").encode(),
        capture_output=True,
        check=True,
    )
    monkeypatch.setattr(sys, "stdin", io.StringIO(email + "\n"))
    assert main([]) == 0
    new_stdout = capfd.readouterr().out.encode()
    assert new_stdout == legacy.stdout
