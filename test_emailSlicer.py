import io
import os
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from emailSlicer import main, slice_email

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "emailSlicer.py")

PROMPT = "Please enter your Email Id:"
ERROR = "Please enter a valid Email Id: it must contain exactly one '@' (found {})."
# Captured from the original script; note the two spaces before each value.
VALID_OUTPUT = [
    PROMPT,
    "Your username is:  avimax37",
    "Your domain is:  gmail.com",
]


class SliceEmailTests(unittest.TestCase):
    def assert_rejected(self, email, count):
        with self.assertRaises(ValueError) as caught:
            slice_email(email)
        self.assertEqual(str(caught.exception), ERROR.format(count))

    def test_splits_normal_address(self):
        self.assertEqual(slice_email("avimax37@gmail.com"), ("avimax37", "gmail.com"))

    def test_strips_surrounding_whitespace(self):
        self.assertEqual(slice_email(" \t\navimax37@gmail.com\n\t "), ("avimax37", "gmail.com"))

    def test_keeps_inner_whitespace(self):
        self.assertEqual(slice_email("a b@g mail.com"), ("a b", "g mail.com"))

    def test_rejects_missing_at(self):
        self.assert_rejected("avimax37gmail.com", 0)

    def test_rejects_empty_input(self):
        self.assert_rejected("", 0)

    def test_rejects_whitespace_only_input(self):
        self.assert_rejected(" \t\n ", 0)

    def test_rejects_separated_ats(self):
        self.assert_rejected("a@b@c.com", 2)

    def test_rejects_adjacent_ats(self):
        self.assert_rejected("a@@b.com", 2)

    def test_accepts_empty_username(self):
        self.assertEqual(slice_email("@gmail.com"), ("", "gmail.com"))

    def test_accepts_empty_domain(self):
        self.assertEqual(slice_email("user@"), ("user", ""))


class MainTests(unittest.TestCase):
    def run_main(self, line):
        output = io.StringIO()
        with patch("builtins.input", return_value=line), redirect_stdout(output):
            main()
        return output.getvalue().split("\n")

    def test_prints_username_and_domain(self):
        self.assertEqual(self.run_main("  avimax37@gmail.com  "), VALID_OUTPUT + [""])

    def test_prints_error_for_invalid_input(self):
        self.assertEqual(self.run_main("a@b@c.com"), [PROMPT, ERROR.format(2), ""])

    def test_does_not_catch_decode_errors(self):
        error = UnicodeDecodeError("utf-8", b"\xe9", 0, 1, "invalid continuation byte")
        with patch("builtins.input", side_effect=error), redirect_stdout(io.StringIO()):
            with self.assertRaises(UnicodeDecodeError):
                main()


class ScriptTests(unittest.TestCase):
    def run_python(self, args, stdin):
        return subprocess.run(
            [sys.executable, *args],
            input=stdin,
            capture_output=True,
            text=True,
            cwd=HERE,
            timeout=30,
        )

    def test_valid_address(self):
        result = self.run_python([SCRIPT], "avimax37@gmail.com\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.split("\n"), VALID_OUTPUT + [""])

    def test_invalid_address(self):
        result = self.run_python([SCRIPT], "a@b@c.com\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.split("\n"), [PROMPT, ERROR.format(2), ""])

    def test_import_has_no_side_effects(self):
        result = self.run_python(["-c", "import emailSlicer"], "")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
