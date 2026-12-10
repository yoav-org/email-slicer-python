"""Email slicer: split an email address into its username and domain.

Run as a script, it prompts for an email address on stdin and prints the
username (text before the first ``@``) and the domain (text after it).
"""


def slice_email(email: str) -> tuple[str, str] | None:
    """Split an email address on its first ``@``.

    Args:
        email: The email address to split.

    Returns:
        A ``(username, domain)`` tuple, or ``None`` if ``email`` contains no ``@``.
    """
    index = email.find("@")
    if index == -1:
        return None
    return email[:index], email[index + 1:]


def main() -> None:
    """Prompt for an email address and print its username and domain."""
    print("Please enter your Email Id:")
    email = input().strip()

    parts = slice_email(email)
    if parts is not None:
        username, domain = parts
        print("Your username is: ", username)
        print("Your domain is: ", domain)
    else:
        print("Please enter a valid Email Id.")


if __name__ == "__main__":
    main()
