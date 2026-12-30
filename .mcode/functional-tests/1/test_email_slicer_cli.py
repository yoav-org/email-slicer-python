"""Functional tests for `python emailSlicer.py`, run as a real subprocess.

Expected output is written out literally (including the two spaces after the
colon) so that any change to the wording or spacing fails the test.
"""

import subprocess
import sys
from pathlib import Path

# .mcode/functional-tests/1/<this file> -> repo root
REPO_ROOT = Path(__file__).resolve().parents[3]

PROMPT = "Please enter your Email Id:\n"
EMPTY = "Please enter a valid Email Id: the input is empty.\n"
ONE_AT = "Please enter a valid Email Id: it must contain exactly one '@'.\n"


def sliced(username, domain):
    return f"Your username is:  {username}\nYour domain is:  {domain}\n"


def run_script(**stdin_kwargs):
    result = subprocess.run(
        [sys.executable, "emailSlicer.py"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        timeout=30,
        **stdin_kwargs,
    )
    print(f"EXIT={result.returncode}")
    print(f"STDOUT={result.stdout!r}")
    print(f"STDERR={result.stderr!r}")
    return result


def assert_result(result, expected_stdout):
    assert result.stdout == expected_stdout
    assert result.stderr == ""
    assert result.returncode == 0


class TestValidAddress:
    def test_cli_valid_address(self):
        assert_result(
            run_script(input="avimax37@gmail.com\n"),
            PROMPT + sliced("avimax37", "gmail.com"),
        )

    def test_cli_surrounding_whitespace_stripped(self):
        assert_result(
            run_script(input="  \t avimax37@gmail.com \t  \n"),
            PROMPT + sliced("avimax37", "gmail.com"),
        )


class TestEmptyInput:
    def test_cli_empty_line(self):
        assert_result(run_script(input="\n"), PROMPT + EMPTY)

    def test_cli_whitespace_only(self):
        assert_result(run_script(input="   \t  \n"), PROMPT + EMPTY)

    def test_cli_closed_input(self):
        # No line at all: the script reads from the null device and hits EOF.
        assert_result(run_script(stdin=subprocess.DEVNULL), PROMPT + EMPTY)


class TestAtSignCount:
    def test_cli_no_at_sign(self):
        assert_result(run_script(input="avimax37.gmail.com\n"), PROMPT + ONE_AT)

    def test_cli_adjacent_extra_at_sign(self):
        assert_result(run_script(input="a@@b.com\n"), PROMPT + ONE_AT)

    def test_cli_separated_extra_at_sign(self):
        assert_result(run_script(input="a@b@c\n"), PROMPT + ONE_AT)


class TestEmptyPartsStillAccepted:
    def test_cli_only_at_sign(self):
        assert_result(run_script(input="@\n"), PROMPT + sliced("", ""))

    def test_cli_empty_domain(self):
        assert_result(run_script(input="a@\n"), PROMPT + sliced("a", ""))

    def test_cli_empty_username(self):
        assert_result(
            run_script(input="@gmail.com\n"), PROMPT + sliced("", "gmail.com")
        )


class TestAsksOnce:
    def test_cli_no_retry_after_rejection(self):
        # A second, valid line must be ignored: one prompt, one message, exit 0.
        assert_result(
            run_script(input="a@b@c\navimax37@gmail.com\n"), PROMPT + ONE_AT
        )


class TestImport:
    def test_import_does_not_block_on_input(self):
        # stdin is an open pipe that is never written to or closed while we
        # wait, so an import that still calls input() would hang here.
        code = (
            "import emailSlicer; "
            "print(emailSlicer.slice_email('avimax37@gmail.com'))"
        )
        process = subprocess.Popen(
            [sys.executable, "-c", code],
            cwd=REPO_ROOT,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        try:
            returncode = process.wait(timeout=30)
            stdout = process.stdout.read()
            stderr = process.stderr.read()
        finally:
            process.kill()
            process.communicate()
        print(f"EXIT={returncode}")
        print(f"STDOUT={stdout!r}")
        print(f"STDERR={stderr!r}")
        assert stdout == "('avimax37', 'gmail.com')\n"
        assert stderr == ""
        assert returncode == 0
