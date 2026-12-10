"""Email slicer: split an email address into its username and domain.

Run as a script, it prompts for an email address on stdin and prints the
username (text before the ``@``), the domain (text after it) and the
top-level domain. The address is lower-cased and must contain exactly one
``@`` to be considered valid.
"""


def slice_email(email: str) -> tuple[str, str] | None:
    """Split an email address on its single ``@``.

    Args:
        email: The email address to split.

    Returns:
        A ``(username, domain)`` tuple, or ``None`` unless ``email`` contains
        exactly one ``@``.
    """
    if email.count("@") != 1:
        return None
    username, domain = email.split("@")
    return username, domain


def main() -> None:
    """Prompt for an email address and print its username, domain and TLD."""
    print("Please enter your Email Id:")
    email = input().strip().lower()

    parts = slice_email(email)
    if parts is not None:
        username, domain = parts
        print("Your username is: ", username)
        print("Your domain is: ", domain)
        print("Your TLD is: ", domain.rsplit(".", 1)[-1])
    else:
        print("Please enter a valid Email Id.")


if __name__ == "__main__":
    main()
