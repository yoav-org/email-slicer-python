import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from emailSlicer import main, slice_email

PROMPT = "Please enter your Email Id:\n"
INVALID = "Please enter a valid Email Id.\n"


class SliceEmailTests(unittest.TestCase):
    def test_valid_addresses(self) -> None:
        cases = {
            "avimax37@gmail.com": ("avimax37", "gmail.com"),
            "user+tag@gmail.com": ("user+tag", "gmail.com"),
            "user@mail.example.co.uk": ("user", "mail.example.co.uk"),
        }
        for email, expected in cases.items():
            with self.subTest(email=email):
                self.assertEqual(slice_email(email), expected)

    def test_invalid_addresses(self) -> None:
        cases = [
            "",
            "abc",
            "@",
            "a@",
            "@b.com",
            "a@b@c",
            "a b@c.com",
            "a@b",
            "a@.com",
            "a@b..com",
            "a@b.com.",
        ]
        for email in cases:
            with self.subTest(email=email):
                with self.assertRaises(ValueError):
                    slice_email(email)


class MainTests(unittest.TestCase):
    def run_main(self, typed: str | type[EOFError]) -> str:
        output = io.StringIO()
        with patch("builtins.input", side_effect=[typed]):
            with redirect_stdout(output):
                main()
        return output.getvalue()

    def test_valid_address(self) -> None:
        self.assertEqual(
            self.run_main("  avimax37@gmail.com  "),
            PROMPT
            + "Your username is:  avimax37\n"
            + "Your domain is:  gmail.com\n",
        )

    def test_invalid_address(self) -> None:
        self.assertEqual(self.run_main("abc"), PROMPT + INVALID)

    def test_end_of_input(self) -> None:
        self.assertEqual(self.run_main(EOFError), PROMPT + INVALID)


if __name__ == "__main__":
    unittest.main()
