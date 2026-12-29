"""Functional tests for emailSlicer (milestone 1).

Every test starts a fresh interpreter from the repo root and compares the whole
stdout, the exit code and stderr (for an uncaught error, only the last stderr
line is matched). Expected strings come from the specification
and from the print calls of the pre-milestone script (commit 9913c2c).
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[3]
PROMPT = "Please enter your Email Id:\n"


def success(username, domain):
    # print("...: ", value) yields two spaces before the value.
    return f"{PROMPT}Your username is:  {username}\nYour domain is:  {domain}\n"


def rejected(count):
    return (
        f"{PROMPT}Please enter a valid Email Id: "
        f"it must contain exactly one '@' (found {count}).\n"
    )


def run(args, stdin):
    result = subprocess.run(
        [sys.executable, *args],
        input=stdin,
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
        timeout=15,
    )
    # Shown with "pytest -rP" so the real output can be recorded as evidence.
    print(f"exit={result.returncode} stdout={result.stdout!r} stderr={result.stderr!r}")
    return result


def check(result, expected_stdout):
    assert result.returncode == 0
    assert result.stdout == expected_stdout
    assert result.stderr == ""


LONG_NAME = "a" * 1000

CLI_CASES = {
    "valid_address": ("avimax37@gmail.com\n", success("avimax37", "gmail.com")),
    "strips_surrounding_whitespace": (
        " \t avimax37@gmail.com \t \r\n",
        success("avimax37", "gmail.com"),
    ),
    "keeps_inner_whitespace": ("avi max@gmail .com\n", success("avi max", "gmail .com")),
    "no_at": ("avimax37.gmail.com\n", rejected(0)),
    "empty_line": ("\n", rejected(0)),
    "whitespace_only": ("  \t  \n", rejected(0)),
    "two_separated_ats": ("a@b@c.com\n", rejected(2)),
    "two_adjacent_ats": ("a@@b.com\n", rejected(2)),
    "three_ats": ("@a@b@\n", rejected(3)),
    "empty_username_accepted": ("@gmail.com\n", success("", "gmail.com")),
    "empty_domain_accepted": ("user@\n", success("user", "")),
    "only_at_accepted": ("@\n", success("", "")),
    "long_username": (f"{LONG_NAME}@example.com\n", success(LONG_NAME, "example.com")),
    "no_trailing_newline": ("user@example.com", success("user", "example.com")),
    "reads_only_first_line": (
        "first@example.com\na@b@c.com\n",
        success("first", "example.com"),
    ),
}


@pytest.mark.parametrize("stdin,expected", CLI_CASES.values(), ids=CLI_CASES.keys())
def test_cli(stdin, expected):
    check(run(["emailSlicer.py"], stdin), expected)


def test_import_has_no_side_effects():
    # A line is waiting on stdin: importing must neither print nor consume it.
    code = "import sys, emailSlicer; sys.stdout.write(sys.stdin.read())"
    check(run(["-c", code], "untouched\n"), "untouched\n")


def test_slice_email_returns_tuple_and_raises_without_io():
    code = (
        "from emailSlicer import slice_email\n"
        "print(repr(slice_email('  avimax37@gmail.com\\n')))\n"
        "for bad in ('', 'a@b@c.com'):\n"
        "    try:\n"
        "        slice_email(bad)\n"
        "    except ValueError as error:\n"
        "        print(error)\n"
    )
    check(
        run(["-c", code], ""),
        "('avimax37', 'gmail.com')\n"
        "Please enter a valid Email Id: it must contain exactly one '@' (found 0).\n"
        "Please enter a valid Email Id: it must contain exactly one '@' (found 2).\n",
    )


def test_main_returns_none_without_reprompting():
    # The second line must be left unread after a rejection.
    code = (
        "import sys, emailSlicer\n"
        "print(repr(emailSlicer.main()))\n"
        "print(repr(sys.stdin.readline()))\n"
    )
    check(
        run(["-c", code], "a@b@c.com\nuser@example.com\n"),
        rejected(2) + "None\n'user@example.com\\n'\n",
    )


def run_bytes(stdin):
    """Run the script with strict UTF-8 standard streams, without text translation."""
    result = subprocess.run(
        [sys.executable, "emailSlicer.py"],
        input=stdin,
        capture_output=True,
        cwd=REPO_ROOT,
        env={**os.environ, "PYTHONIOENCODING": "utf-8:strict"},
        timeout=15,
    )
    print(f"exit={result.returncode} stdout={result.stdout!r} stderr={result.stderr!r}")
    return result


def native(text):
    # The bytes print() writes on this platform.
    return text.replace("\n", os.linesep).encode("utf-8")


@pytest.mark.parametrize(
    "stdin,expected",
    [
        (b"avimax37@gmail.com\n", success("avimax37", "gmail.com")),
        ("josé@example.com\n".encode("utf-8"), success("josé", "example.com")),
        (b"a@b@c.com\n", rejected(2)),
    ],
    ids=["ascii_address", "utf8_address", "rejected_address"],
)
def test_cli_output_bytes(stdin, expected):
    result = run_bytes(stdin)
    assert result.returncode == 0
    assert result.stdout == native(expected)
    assert result.stderr == b""


@pytest.mark.parametrize(
    "stdin",
    [b"jos\xe9@example.com\n", b"jos\xe9\n"],
    ids=["with_at", "without_at"],
)
def test_cli_undecodable_input_is_not_reported_as_rejection(stdin):
    # A Latin-1 byte under strict UTF-8: the decode error is not caught.
    result = run_bytes(stdin)
    assert result.returncode == 1
    assert result.stdout == native(PROMPT)
    assert b"Traceback (most recent call last)" in result.stderr
    assert result.stderr.splitlines()[-1].startswith(b"UnicodeDecodeError: ")
