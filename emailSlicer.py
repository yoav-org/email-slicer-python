"""Email Slicer: split an email address into its username and domain."""


def slice_email(email: str) -> tuple[str, str]:
    """Split an email address into its username and domain.

    Args:
        email: The email address to slice, e.g. ``"avimax37@gmail.com"``.
            Surrounding whitespace must be stripped by the caller.

    Returns:
        A ``(username, domain)`` tuple.

    Raises:
        TypeError: If ``email`` is not a string.
        ValueError: If ``email`` does not contain exactly one ``@``, has an
            empty username or domain, or contains whitespace.
    """
    if not isinstance(email, str):
        raise TypeError(f"email must be a str, not {type(email).__name__}")
    if any(ch.isspace() for ch in email):
        raise ValueError("email must not contain whitespace")
    if email.count("@") != 1:
        raise ValueError("email must contain exactly one '@'")
    username, domain = email.split("@")
    if not username or not domain:
        raise ValueError("email must have a non-empty username and domain")
    return username, domain


def main() -> None:
    """Prompt for an email address and print its username and domain.

    Prints ``Please enter a valid Email Id.`` if the input is not valid, then
    always prints a farewell line.
    """
    print("Please enter your Email Id:")
    email = input().strip()
    try:
        username, domain = slice_email(email)
    except ValueError:
        print("Please enter a valid Email Id.")
    else:
        print("Your username is: ", username)
        print("Your domain is: ", domain)
    print("Thanks for using Email Slicer")


if __name__ == "__main__":
    main()
