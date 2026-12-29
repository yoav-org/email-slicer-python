"""Functional tests for emailSlicer.py, run as a real process against the spec.

Every test compares the complete stdout, the exit code and stderr. Input is sent
as bytes so line endings reach the program unchanged.
"""

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]

PROMPT = "Please enter your Email Id:\n"
MISSING_AT = "Please enter a valid Email Id. It must contain '@'.\n"
EMPTY_USERNAME = "Please enter a valid Email Id. The username before '@' is empty.\n"
EMPTY_DOMAIN = "Please enter a valid Email Id. The domain after '@' is empty.\n"


def sliced(username, domain):
    # The spec keeps the success output unchanged: two spaces after each colon.
    return f"Your username is:  {username}\nYour domain is:  {domain}\n"


def check(stdin_text, expected):
    result = subprocess.run(
        [sys.executable, "-B", "emailSlicer.py"],
        cwd=REPO_ROOT,
        input=stdin_text.encode(),
        capture_output=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr.decode()
    assert result.stdout.decode() == PROMPT + expected
    assert result.stderr == b""


class TestValidAddress:
    def test_valid_address(self):
        check("avimax37@gmail.com\n", sliced("avimax37", "gmail.com"))

    def test_surrounding_spaces_are_stripped(self):
        check("  avimax37@gmail.com  \n", sliced("avimax37", "gmail.com"))

    def test_splits_at_first_at_sign(self):
        check("a@b@c\n", sliced("a", "b@c"))

    def test_shortest_valid_address(self):
        check("a@b\n", sliced("a", "b"))

    def test_second_at_sign_counts_as_domain(self):
        check("avimax37@@\n", sliced("avimax37", "@"))

    def test_no_checks_beyond_the_three_rules(self):
        check("a b@no_dot!\n", sliced("a b", "no_dot!"))

    def test_very_long_address(self):
        user, domain = "u" * 10000, "d" * 10000
        check(f"{user}@{domain}\n", sliced(user, domain))


class TestMissingAtSign:
    def test_missing_at_sign(self):
        check("avimax37gmail.com\n", MISSING_AT)

    def test_empty_line(self):
        check("\n", MISSING_AT)

    def test_whitespace_only_line(self):
        check("  \t  \n", MISSING_AT)


class TestEmptyUsername:
    def test_empty_username(self):
        check("@gmail.com\n", EMPTY_USERNAME)

    def test_only_at_sign(self):
        check("@\n", EMPTY_USERNAME)

    def test_two_at_signs_only(self):
        check("@@\n", EMPTY_USERNAME)

    def test_empty_username_after_stripping(self):
        check("   @gmail.com\n", EMPTY_USERNAME)


class TestEmptyDomain:
    def test_empty_domain(self):
        check("avimax37@\n", EMPTY_DOMAIN)

    def test_empty_domain_after_stripping(self):
        check("avimax37@ \t \n", EMPTY_DOMAIN)

    def test_empty_domain_with_crlf_line_ending(self):
        check("avimax37@\r\n", EMPTY_DOMAIN)


class TestStdinHandling:
    def test_invalid_input_does_not_prompt_again(self):
        check("avimax37@\navimax37@gmail.com\n", EMPTY_DOMAIN)

    def test_address_without_trailing_newline(self):
        check("avimax37@gmail.com", sliced("avimax37", "gmail.com"))
