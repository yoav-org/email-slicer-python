"""Email slicer: split an email address into its username and domain.

An email id is considered valid if it contains an ``@``; otherwise it is invalid.
"""


def split_email(email: str) -> tuple[str, str] | None:
    """Split an email address at its first ``@``.

    Args:
        email: The email address to split.

    Returns:
        A ``(username, domain)`` tuple, where username is everything before the
        first ``@`` and domain is everything after it, or ``None`` if the email
        contains no ``@``.
    """
    index = email.find("@")
    if index == -1:
        return None
    return email[:index], email[index + 1:]


def main() -> None:
    """Prompt for an email id on stdin and print its username and domain."""
    print("Please enter your Email Id:")
    email = input().strip()

    parts = split_email(email)
    if parts is not None:
        username, domain = parts
        print("Your username is: ", username)
        print("Your domain is: ", domain)
    else:
        print("Please enter a valid Email Id.")


if __name__ == "__main__":
    main()
