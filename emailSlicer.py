"""Split an email address into its username and domain.

Reads an email address from standard input. If it contains ``@``, the text
before the first ``@`` is the username and the text after it is the domain;
otherwise the email address is reported as invalid.
"""


def split_email(email: str) -> tuple[str, str] | None:
    """Splits an email address at its first ``@``.

    Args:
        email: The email address to split.

    Returns:
        A ``(username, domain)`` tuple, or ``None`` if ``email`` contains no
        ``@``.
    """
    index = email.find("@")
    if index == -1:
        return None
    username = email[:index]  # from 0 to index < @
    domain = email[index + 1:]  # from index > @ to end
    return username, domain


def main() -> None:
    """Prompts for an email address and prints its username and domain.

    Prints an error message if the email address does not contain ``@``.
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
