import io
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

from emailSlicer import main, slice_email

SCRIPT = Path(__file__).resolve().parent / "emailSlicer.py"

# Expected messages are written out literally, not imported from the module,
# so that any change to the program's wording makes these tests fail.


class SliceEmailTests(unittest.TestCase):
    def assert_rejected(self, email, message):
        with self.assertRaises(ValueError) as context:
            slice_email(email)
        self.assertEqual(str(context.exception), message)

    def test_valid_address(self):
        self.assertEqual(
            slice_email("avimax37@gmail.com"), ("avimax37", "gmail.com")
        )

    def test_empty_string(self):
        self.assert_rejected(
            "", "Please enter a valid Email Id: the input is empty."
        )

    def test_no_at_sign(self):
        self.assert_rejected(
            "avimax37.gmail.com",
            "Please enter a valid Email Id: it must contain exactly one '@'.",
        )

    def test_adjacent_extra_at_sign(self):
        self.assert_rejected(
            "a@@b.com",
            "Please enter a valid Email Id: it must contain exactly one '@'.",
        )

    def test_separated_extra_at_sign(self):
        self.assert_rejected(
            "a@b@c",
            "Please enter a valid Email Id: it must contain exactly one '@'.",
        )


class MainTests(unittest.TestCase):
    def test_no_stdin(self):
        output = io.StringIO()
        with mock.patch.object(sys, "stdin", None), redirect_stdout(output):
            main()
        self.assertEqual(
            output.getvalue(),
            "Please enter your Email Id:\n"
            "Please enter a valid Email Id: the input is empty.\n",
        )


class ScriptTests(unittest.TestCase):
    def assert_output(self, stdin_text, expected_stdout):
        # input="" gives the script an already-closed stdin; the timeout
        # keeps a hung script from stalling the test run.
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            input=stdin_text,
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(result.stdout, expected_stdout)
        self.assertEqual(result.stderr, "")
        self.assertEqual(result.returncode, 0)

    def test_valid_address(self):
        self.assert_output(
            "avimax37@gmail.com\n",
            "Please enter your Email Id:\n"
            "Your username is:  avimax37\n"
            "Your domain is:  gmail.com\n",
        )

    def test_blank_line(self):
        self.assert_output(
            "\n",
            "Please enter your Email Id:\n"
            "Please enter a valid Email Id: the input is empty.\n",
        )

    def test_whitespace_only(self):
        self.assert_output(
            "   \t  \n",
            "Please enter your Email Id:\n"
            "Please enter a valid Email Id: the input is empty.\n",
        )

    def test_closed_input(self):
        self.assert_output(
            "",
            "Please enter your Email Id:\n"
            "Please enter a valid Email Id: the input is empty.\n",
        )

    def test_no_at_sign(self):
        self.assert_output(
            "avimax37.gmail.com\n",
            "Please enter your Email Id:\n"
            "Please enter a valid Email Id: it must contain exactly one '@'.\n",
        )

    def test_adjacent_extra_at_sign(self):
        self.assert_output(
            "a@@b.com\n",
            "Please enter your Email Id:\n"
            "Please enter a valid Email Id: it must contain exactly one '@'.\n",
        )

    def test_separated_extra_at_sign(self):
        self.assert_output(
            "a@b@c\n",
            "Please enter your Email Id:\n"
            "Please enter a valid Email Id: it must contain exactly one '@'.\n",
        )


if __name__ == "__main__":
    unittest.main()
