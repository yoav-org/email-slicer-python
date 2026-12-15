"""Email slicer: split an email address into its username and domain."""

from typing import NamedTuple

MAX_LOCAL_LENGTH = 64
MAX_DOMAIN_LENGTH = 255
MAX_LABEL_LENGTH = 63


class InvalidEmailError(ValueError):
    """Raised when an email address is malformed."""


class EmailParts(NamedTuple):
    """The username and domain of an email address."""

    username: str
    domain: str


def _parse_email(email: str) -> EmailParts:
    """Validate an email address and split it into username and domain.

    Args:
        email: The email address to parse.

    Returns:
        The username (before ``@``) and domain (after ``@``).

    Raises:
        InvalidEmailError: If the address is empty, contains whitespace, does
            not contain exactly one ``@``, has an empty or over-long local
            part or domain, or has a domain without a dot or with empty,
            over-long or hyphen-edged labels.
    """
    if not email:
        raise InvalidEmailError("email is empty")
    if any(ch.isspace() for ch in email):
        raise InvalidEmailError("email contains whitespace")
    if email.count("@") != 1:
        raise InvalidEmailError("email must contain exactly one '@'")
    username, domain = email.split("@")
    if not username:
        raise InvalidEmailError("local part is empty")
    if not domain:
        raise InvalidEmailError("domain is empty")
    if len(username) > MAX_LOCAL_LENGTH:
        raise InvalidEmailError("local part is too long")
    if len(domain) > MAX_DOMAIN_LENGTH:
        raise InvalidEmailError("domain is too long")
    if "." not in domain:
        raise InvalidEmailError("domain must contain a dot")
    for label in domain.split("."):
        if not label:
            raise InvalidEmailError("domain has an empty label")
        if len(label) > MAX_LABEL_LENGTH:
            raise InvalidEmailError("domain label is too long")
        if label.startswith("-") or label.endswith("-"):
            raise InvalidEmailError("domain label starts or ends with a hyphen")
    return EmailParts(username, domain)


def validate_email(email: str) -> None:
    """Validate an email address.

    Args:
        email: The email address to validate.

    Raises:
        InvalidEmailError: If the address is malformed (see ``_parse_email``).
    """
    _parse_email(email)


def slice_email(email: str) -> EmailParts:
    """Split an email address into username and domain.

    Args:
        email: The email address to slice.

    Returns:
        The username (before ``@``) and domain (after ``@``).

    Raises:
        InvalidEmailError: If the email address is not valid.
    """
    return _parse_email(email)


def main() -> None:
    """Prompt for an email address and print its username and domain."""
    print("Please enter your Email Id:")
    email = input().strip()
    try:
        parts = slice_email(email)
    except InvalidEmailError:
        print("Please enter a valid Email Id.")
        return
    print("Your username is: ", parts.username)
    print("Your domain is: ", parts.domain)


if __name__ == "__main__":
    main()
