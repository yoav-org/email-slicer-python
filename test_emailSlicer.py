import unittest
from unittest.mock import call, patch

from emailSlicer import main, slice_email


class SliceEmailTests(unittest.TestCase):
    def test_normal_address(self) -> None:
        self.assertEqual(slice_email("avimax37@gmail.com"), ("avimax37", "gmail.com"))

    def test_no_at_returns_none(self) -> None:
        self.assertIsNone(slice_email("avimax37gmail.com"))

    def test_empty_string_returns_none(self) -> None:
        self.assertIsNone(slice_email(""))

    def test_multiple_at_splits_on_first(self) -> None:
        self.assertEqual(slice_email("a@b@c.com"), ("a", "b@c.com"))

    def test_empty_username(self) -> None:
        self.assertEqual(slice_email("@gmail.com"), ("", "gmail.com"))

    def test_empty_domain(self) -> None:
        self.assertEqual(slice_email("user@"), ("user", ""))


class MainTests(unittest.TestCase):
    def test_valid_input(self) -> None:
        with patch("builtins.input", return_value="  avimax37@gmail.com  "), \
                patch("builtins.print") as mock_print:
            main()
        self.assertEqual(
            mock_print.call_args_list,
            [
                call("Please enter your Email Id:"),
                call("Your username is: ", "avimax37"),
                call("Your domain is: ", "gmail.com"),
            ],
        )

    def test_invalid_input(self) -> None:
        with patch("builtins.input", return_value="not-an-email"), \
                patch("builtins.print") as mock_print:
            main()
        self.assertEqual(
            mock_print.call_args_list,
            [
                call("Please enter your Email Id:"),
                call("Please enter a valid Email Id."),
            ],
        )


if __name__ == "__main__":
    unittest.main()
