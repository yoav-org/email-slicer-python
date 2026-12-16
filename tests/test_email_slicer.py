import io
import os
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import emailSlicer  # noqa: E402


class SliceEmailValidTests(unittest.TestCase):
    def test_standard_address(self):
        self.assertEqual(emailSlicer.slice_email("avimax37@gmail.com"), ("avimax37", "gmail.com"))

    def test_surrounding_whitespace(self):
        self.assertEqual(emailSlicer.slice_email("  user@example.com \n"), ("user", "example.com"))

    def test_minimal_address(self):
        self.assertEqual(emailSlicer.slice_email("a@b.co"), ("a", "b.co"))

    def test_subdomain(self):
        self.assertEqual(emailSlicer.slice_email("me@mail.example.co.uk"), ("me", "mail.example.co.uk"))

    def test_plus_tag(self):
        self.assertEqual(emailSlicer.slice_email("me+tag@example.com"), ("me+tag", "example.com"))


class SliceEmailInvalidTests(unittest.TestCase):
    def assert_invalid(self, value):
        with self.assertRaises(ValueError):
            emailSlicer.slice_email(value)

    def test_no_at(self):
        self.assert_invalid("userexample.com")

    def test_multiple_at(self):
        self.assert_invalid("a@b@example.com")

    def test_empty_username(self):
        self.assert_invalid("@example.com")

    def test_empty_domain(self):
        self.assert_invalid("user@")

    def test_no_dot_in_domain(self):
        self.assert_invalid("user@localhost")

    def test_empty_domain_labels(self):
        for value in ("user@.com", "user@example.", "user@a..com"):
            with self.subTest(value=value):
                self.assert_invalid(value)

    def test_empty_string(self):
        self.assert_invalid("")
        self.assert_invalid("   ")

    def test_inner_spaces(self):
        self.assert_invalid("us er@example.com")
        self.assert_invalid("user@exa mple.com")


class CliTests(unittest.TestCase):
    def run_main(self, text):
        out = io.StringIO()
        with patch("builtins.input", return_value=text), redirect_stdout(out):
            try:
                emailSlicer.main()
                code = None
            except SystemExit as exc:
                code = exc.code
        return out.getvalue(), code

    def test_valid_output_format(self):
        out, code = self.run_main("avimax37@gmail.com")
        self.assertIsNone(code)
        self.assertEqual(
            out,
            "Please enter your Email Id:\n"
            "Your username is:  avimax37\n"
            "Your domain is:  gmail.com\n",
        )

    def test_invalid_exits_nonzero(self):
        out, code = self.run_main("not-an-email")
        self.assertEqual(code, 1)
        self.assertIn("Please enter a valid Email Id.", out)
        self.assertNotIn("Your username is:", out)


if __name__ == "__main__":
    unittest.main()
