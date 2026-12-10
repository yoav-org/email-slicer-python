import dataclasses

import pytest

from email_slicer import InvalidEmailError, SlicedEmail, __version__, slice_email


@pytest.mark.parametrize(
    ("email", "username", "domain"),
    [
        ("avimax37@gmail.com", "avimax37", "gmail.com"),
        ("  avimax37@gmail.com  ", "avimax37", "gmail.com"),
        ("user+tag@example.com", "user+tag", "example.com"),
        ("first.last@example.com", "first.last", "example.com"),
        ("a@mail.sub.example.co.uk", "a", "mail.sub.example.co.uk"),
        ("a@my-host.example.com", "a", "my-host.example.com"),
        ("a@b1.c2", "a", "b1.c2"),
        ("a" * 64 + "@example.com", "a" * 64, "example.com"),
        ("a@" + "b" * 63 + ".com", "a", "b" * 63 + ".com"),
    ],
)
def test_valid(email: str, username: str, domain: str) -> None:
    assert slice_email(email) == SlicedEmail(username, domain)


@pytest.mark.parametrize(
    "email",
    [
        "",
        "   ",
        "plainaddress",
        "a@b@c",
        "@",
        "@example.com",
        "user@",
        "a b@example.com",
        "user@exa mple.com",
        "user@example.com\nother",
        "user@localhost",
        "user@.com",
        "user@example.",
        "user@example..com",
        "user@-example.com",
        "user@example-.com",
        "user@exa_mple.com",
        "user@exämple.com",
        "a" * 65 + "@example.com",
        "a@" + "b" * 64 + ".com",
        "a@" + ".".join(["b" * 63] * 4),
        "a" * 64 + "@" + ".".join(["b" * 61, "c" * 61, "d" * 61, "e" * 61]),
    ],
)
def test_invalid(email: str) -> None:
    with pytest.raises(InvalidEmailError):
        slice_email(email)


def test_total_length_boundary() -> None:
    # 1-char local part + "@" + 252-char domain == 254 total (the maximum).
    domain = ".".join(["b" * 63, "c" * 63, "d" * 63, "e" * 60])
    assert len(domain) == 252
    assert slice_email("a@" + domain).domain == domain
    with pytest.raises(InvalidEmailError, match="too long"):
        slice_email("ab@" + domain)


def test_total_length_limit() -> None:
    domain = ".".join(["b" * 63, "c" * 63, "d" * 63, "e" * 55])
    with pytest.raises(InvalidEmailError, match="too long"):
        slice_email("a" * 64 + "@" + domain)


def test_error_is_value_error() -> None:
    assert issubclass(InvalidEmailError, ValueError)


def test_dataclass_frozen() -> None:
    result = slice_email("a@b.com")
    with pytest.raises(dataclasses.FrozenInstanceError):
        result.username = "x"  # type: ignore[misc]


def test_version() -> None:
    assert isinstance(__version__, str)
