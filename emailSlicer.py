"""Email Slicer: split an email address into its username and domain."""

from typing import Tuple


def is_valid_email(email: str) -> bool:
    """Check whether an email id is considered valid.

    An email id is valid if it contains an ``@`` character.

    Args:
        email: The email id to check.

    Returns:
        True if ``email`` contains ``@``, otherwise False.
    """
    return email.find("@") != -1


def slice_email(email: str) -> Tuple[str, str]:
    """Slice an email id at the first ``@`` into username and domain.

    Args:
        email: An email id containing at least one ``@``.

    Returns:
        A ``(username, domain)`` tuple.

    Raises:
        ValueError: If ``email`` does not contain ``@``.
    """
    at = email.index("@")
    return email[:at], email[at + 1:]


def main() -> None:
    """Prompt for an email id and print its username and domain."""
    print("Please enter your Email Id:")
    email = input().strip()

    if is_valid_email(email):
        username, domain = slice_email(email)
        print("Your username is: ", username)
        print("Your domain is: ", domain)
    else:
        print("Please enter a valid Email Id.")


if __name__ == "__main__":
    main()
