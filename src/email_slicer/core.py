"""Pure validation and splitting logic."""

from __future__ import annotations

import re
from dataclasses import dataclass

MAX_LOCAL_LENGTH = 64
MAX_DOMAIN_LENGTH = 253
MAX_TOTAL_LENGTH = 254
MAX_LABEL_LENGTH = 63

_LABEL_RE = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?")


class InvalidEmailError(ValueError):
    """Raised when a string is not an acceptable email address."""


@dataclass(frozen=True)
class SlicedEmail:
    """The two halves of an email address."""

    username: str
    domain: str


def _validate_domain(domain: str) -> None:
    if len(domain) > MAX_DOMAIN_LENGTH:  # pragma: no cover - implied by the total limit
        raise InvalidEmailError("domain is too long")
    labels = domain.split(".")
    if len(labels) < 2:
        raise InvalidEmailError("domain must contain at least two labels")
    for label in labels:
        if len(label) > MAX_LABEL_LENGTH:
            raise InvalidEmailError("domain label is too long")
        if not _LABEL_RE.fullmatch(label):
            raise InvalidEmailError(f"invalid domain label: {label!r}")


def slice_email(email: str) -> SlicedEmail:
    """Split ``email`` into username and domain, validating it first.

    Surrounding whitespace is stripped. Raises :class:`InvalidEmailError`
    if the address is not acceptable.
    """
    email = email.strip()
    if any(ch.isspace() for ch in email):
        raise InvalidEmailError("email must not contain whitespace")
    if email.count("@") != 1:
        raise InvalidEmailError("email must contain exactly one '@'")
    if len(email) > MAX_TOTAL_LENGTH:
        raise InvalidEmailError("email is too long")
    username, domain = email.split("@")
    if not username:
        raise InvalidEmailError("username must not be empty")
    if not domain:
        raise InvalidEmailError("domain must not be empty")
    if len(username) > MAX_LOCAL_LENGTH:
        raise InvalidEmailError("username is too long")
    _validate_domain(domain)
    return SlicedEmail(username=username, domain=domain)
