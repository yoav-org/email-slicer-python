"""Email slicer: split an email address into its username and domain."""


def is_valid_email(email: str) -> bool:
    """Check whether an email address is valid.

    An email address is considered valid if it contains an "@".

    Args:
        email: The email address to check.

    Returns:
        True if the email contains an "@", otherwise False.
    """
    return email.find("@") != -1


def slice_email(email: str) -> tuple[str, str] | None:
    """Split an email address at the first "@" into username and domain.

    Args:
        email: The email address to split.

    Returns:
        A ``(username, domain)`` tuple, or None if the email has no "@".
    """
    if not is_valid_email(email):
        return None
    at_index = email.index("@")
    username = email[:at_index]  # from 0 to index < @
    domain = email[at_index + 1:]  # from index > @ to end
    return username, domain


def main() -> None:
    """Prompt for an email address and print its username and domain."""
    print("Please enter your Email Id:")
    email = input().strip()

    sliced = slice_email(email)
    if sliced is not None:
        username, domain = sliced
        print("Your username is: ", username)
        print("Your domain is: ", domain)
    else:
        print("Please enter a valid Email Id.")


if __name__ == "__main__":
    main()
