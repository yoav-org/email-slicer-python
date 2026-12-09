"""Command line interface."""

from email_slicer.slicer import InvalidEmailError, slice_email


def main() -> int:
    """Prompt for an email address and print its parts.

    Returns the process exit code: 0 on success, 1 on invalid input.
    """
    print("Please enter your Email Id:")
    try:
        sliced = slice_email(input())
    except (InvalidEmailError, EOFError):
        print("Please enter a valid Email Id.")
        return 1
    print("Your username is: ", sliced.username)
    print("Your domain is: ", sliced.domain)
    return 0
