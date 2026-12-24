"""Split an email address into its username and domain.

Run the script and enter an email address at the prompt. An address that
contains ``@`` is treated as a valid email Id; otherwise it is invalid.
"""


def slice_email(email: str) -> tuple[str, str] | None:
    """Split an email address at the first ``@``.

    Args:
        email: The email address to split.

    Returns:
        A ``(username, domain)`` tuple, where the username is everything before
        the first ``@`` and the domain is everything after it. Either part may
        be empty. ``None`` if the address contains no ``@``.
    """
    username, separator, domain = email.partition("@")
    if not separator:
        return None
    return username, domain


def main() -> None:
    """Prompt for an email address and print its username and domain.

    Surrounding whitespace is stripped from the input. A message asking for a
    valid email Id is printed if the input contains no ``@``.
    """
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
