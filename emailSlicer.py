"""Email slicer.

Reads an email address from stdin and prints the username and domain around
the first ``@``. An email containing ``@`` is treated as valid; otherwise an
invalid-email message is printed.
"""


def split_email(email: str) -> tuple[str, str] | None:
    """Split an email address at its first ``@``.

    Args:
        email: The email address to split.

    Returns:
        A ``(username, domain)`` tuple, where ``username`` is everything
        before the first ``@`` and ``domain`` is everything after it, or
        ``None`` if ``email`` contains no ``@``.
    """
    index = email.find("@")
    if index == -1:
        return None
    return email[:index], email[index + 1:]


def main() -> None:
    """Prompt for an email address on stdin and print its parts.

    Prints the username and domain if the input contains ``@``, otherwise
    prints an invalid-email message.
    """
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
