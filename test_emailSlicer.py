import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "emailSlicer.py"

PROMPT = "Please enter your Email Id:\n"
MISSING_AT = "Please enter a valid Email Id. It must contain '@'.\n"
EMPTY_USERNAME = "Please enter a valid Email Id. The username before '@' is empty.\n"
EMPTY_DOMAIN = "Please enter a valid Email Id. The domain after '@' is empty.\n"


def sliced(username, domain):
    return f"Your username is:  {username}\nYour domain is:  {domain}\n"


class EmailSlicerTest(unittest.TestCase):
    def assert_output(self, address, expected):
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            input=address + "\n",
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, PROMPT + expected)

    def test_valid_address(self):
        self.assert_output("avimax37@gmail.com", sliced("avimax37", "gmail.com"))

    def test_surrounding_spaces_are_stripped(self):
        self.assert_output("  avimax37@gmail.com  ", sliced("avimax37", "gmail.com"))

    def test_splits_at_first_at_sign(self):
        self.assert_output("a@b@c", sliced("a", "b@c"))

    def test_missing_at_sign(self):
        self.assert_output("avimax37gmail.com", MISSING_AT)

    def test_empty_line(self):
        self.assert_output("", MISSING_AT)

    def test_empty_username(self):
        self.assert_output("@gmail.com", EMPTY_USERNAME)

    def test_only_at_sign_reports_empty_username(self):
        self.assert_output("@", EMPTY_USERNAME)

    def test_empty_domain(self):
        self.assert_output("avimax37@", EMPTY_DOMAIN)


if __name__ == "__main__":
    unittest.main()
