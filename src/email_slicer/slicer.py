"""Pure email slicing and validation logic."""

import re
from dataclasses import dataclass

MAX_ADDRESS_LENGTH = 254
MAX_LOCAL_LENGTH = 64
MAX_DOMAIN_LENGTH = 253
MAX_LABEL_LENGTH = 63

_LABEL_RE = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?")


class InvalidEmailError(ValueError):
    """Raised when an email address is not valid."""


@dataclass(frozen=True)
class SlicedEmail:
    """The parts of an email address."""

    username: str
    domain: str


def _validate_domain(domain: str) -> None:
    if len(domain) > MAX_DOMAIN_LENGTH:
        raise InvalidEmailError("domain is too long")
    if "." not in domain:
        raise InvalidEmailError("domain must contain a dot")
    for label in domain.split("."):
        if len(label) > MAX_LABEL_LENGTH:
            raise InvalidEmailError("domain label is too long")
        if not _LABEL_RE.fullmatch(label):
            raise InvalidEmailError(f"invalid domain label: {label!r}")


def slice_email(address: str) -> SlicedEmail:
    """Split ``address`` into username and domain.

    Raises:
        TypeError: if ``address`` is not a string.
        InvalidEmailError: if ``address`` is not a valid email address.
    """
    if not isinstance(address, str):
        raise TypeError("address must be a string")
    address = address.strip()
    if len(address) > MAX_ADDRESS_LENGTH:
        raise InvalidEmailError("address is too long")
    if address.count("@") != 1:
        raise InvalidEmailError("address must contain exactly one '@'")
    username, domain = address.split("@")
    if not username:
        raise InvalidEmailError("username is empty")
    if not domain:
        raise InvalidEmailError("domain is empty")
    if len(username) > MAX_LOCAL_LENGTH:
        raise InvalidEmailError("username is too long")
    if any(ch.isspace() for ch in username):
        raise InvalidEmailError("username contains whitespace")
    _validate_domain(domain)
    return SlicedEmail(username=username, domain=domain)
