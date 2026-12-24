"""Functional tests for ``python emailSlicer.py``.

Expected output is the exact stdout the pre-milestone script (commit 9913c2c)
produces for the same input, as fixed by the milestone specification. Note the
two spaces after each colon, which come from print's comma form.
"""

import os
import pty
import select
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
PROMPT = "Please enter your Email Id:\n"
INVALID = PROMPT + "Please enter a valid Email Id.\n"
ENV = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"}


def valid(username, domain):
    return f"{PROMPT}Your username is:  {username}\nYour domain is:  {domain}\n"


def run_script(stdin, record_property, *args):
    result = subprocess.run(
        [sys.executable, "emailSlicer.py", *args],
        cwd=REPO,
        env=ENV,
        input=stdin.encode("utf-8"),
        capture_output=True,
        timeout=30,
    )
    stdout = result.stdout.decode("utf-8")
    record_property("actual_output", stdout)
    record_property("actual_exit_code", result.returncode)
    return result.returncode, stdout, result.stderr.decode("utf-8")


def assert_success(outcome, expected_stdout):
    code, stdout, stderr = outcome
    assert code == 0, stderr
    assert stdout == expected_stdout
    assert stderr == ""


class TestValidAddress:
    def test_standard_address(self, record_property):
        outcome = run_script("avimax37@gmail.com\n", record_property)
        assert_success(outcome, valid("avimax37", "gmail.com"))

    def test_surrounding_whitespace_is_stripped(self, record_property):
        outcome = run_script(" \t  avimax37@gmail.com  \t \n", record_property)
        assert_success(outcome, valid("avimax37", "gmail.com"))

    def test_split_at_first_at_sign(self, record_property):
        outcome = run_script("a@b@c\n", record_property)
        assert_success(outcome, valid("a", "b@c"))

    def test_empty_username_accepted(self, record_property):
        outcome = run_script("@gmail.com\n", record_property)
        assert_success(outcome, valid("", "gmail.com"))

    def test_empty_domain_accepted(self, record_property):
        outcome = run_script("avimax37@\n", record_property)
        assert_success(outcome, valid("avimax37", ""))

    def test_lone_at_sign_accepted(self, record_property):
        outcome = run_script("@\n", record_property)
        assert_success(outcome, valid("", ""))

    def test_inner_spaces_and_unicode_preserved(self, record_property):
        outcome = run_script("jo hn é@exämple .com\n", record_property)
        assert_success(outcome, valid("jo hn é", "exämple .com"))

    def test_very_long_address(self, record_property):
        username, domain = "u" * 100_000, "d" * 100_000
        outcome = run_script(f"{username}@{domain}\n", record_property)
        assert_success(outcome, valid(username, domain))


class TestInvalidAddress:
    def test_address_without_at_sign(self, record_property):
        outcome = run_script("avimax37.gmail.com\n", record_property)
        assert_success(outcome, INVALID)

    def test_empty_line(self, record_property):
        outcome = run_script("\n", record_property)
        assert_success(outcome, INVALID)

    def test_whitespace_only_line(self, record_property):
        outcome = run_script("   \t  \n", record_property)
        assert_success(outcome, INVALID)


class TestInputHandling:
    def test_end_of_input_without_a_line(self, record_property):
        code, stdout, stderr = run_script("", record_property)
        assert code == 1
        assert stdout == PROMPT
        assert "EOFError" in stderr

    def test_input_without_trailing_newline(self, record_property):
        outcome = run_script("avimax37@gmail.com", record_property)
        assert_success(outcome, valid("avimax37", "gmail.com"))

    def test_only_first_line_is_used(self, record_property):
        outcome = run_script("first@one.com\nsecond@two.com\n", record_property)
        assert_success(outcome, valid("first", "one.com"))

    def test_command_line_arguments_are_ignored(self, record_property):
        outcome = run_script(
            "avimax37@gmail.com\n", record_property, "other@example.com", "--help"
        )
        assert_success(outcome, valid("avimax37", "gmail.com"))


def read_until(fd, marker, seen, timeout=15.0):
    deadline = time.monotonic() + timeout
    while marker not in seen:
        remaining = deadline - time.monotonic()
        assert remaining > 0, f"timed out waiting for {marker!r}, got {seen!r}"
        if select.select([fd], [], [], remaining)[0]:
            chunk = os.read(fd, 1024)
            assert chunk, f"terminal closed before {marker!r}, got {seen!r}"
            seen += chunk
    return seen


class TestInteractiveTerminal:
    def test_prompt_appears_before_input_is_typed(self, record_property):
        master, slave = pty.openpty()
        process = subprocess.Popen(
            [sys.executable, "emailSlicer.py"],
            cwd=REPO,
            env=ENV,
            stdin=slave,
            stdout=slave,
            stderr=slave,
        )
        os.close(slave)
        try:
            seen = read_until(master, b"Please enter your Email Id:\r\n", b"")
            assert process.poll() is None, "script did not wait for input"
            os.write(master, b"avimax37@gmail.com\n")
            seen = read_until(master, b"Your domain is:  gmail.com\r\n", seen)
            code = process.wait(timeout=15)
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()
            os.close(master)
        record_property("actual_output", seen.decode("utf-8"))
        record_property("actual_exit_code", code)
        assert code == 0
        assert b"Your username is:  avimax37\r\n" in seen
