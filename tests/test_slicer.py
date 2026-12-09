import pytest

from email_slicer import InvalidEmailError, SlicedEmail, slice_email


@pytest.mark.parametrize(
    ("address", "username", "domain"),
    [
        ("avimax37@gmail.com", "avimax37", "gmail.com"),
        ("  avimax37@gmail.com \n", "avimax37", "gmail.com"),
        ("a.b+c@sub.example-site.co.uk", "a.b+c", "sub.example-site.co.uk"),
    ],
)
def test_valid(address: str, username: str, domain: str) -> None:
    assert slice_email(address) == SlicedEmail(username, domain)


@pytest.mark.parametrize(
    "address",
    [
        "",
        "   ",
        "avimax37.gmail.com",
        "a@b@c.com",
        "a@@b.com",
        "@gmail.com",
        "a@",
        "a@localhost",
        "a b@gmail.com",
        "a@gmail .com",
        "a@-gmail.com",
        "a@gmail-.com",
        "a@gmail..com",
        "a@gmail.com.",
        "a@gm_ail.com",
        "a" * 65 + "@gmail.com",
        "a@" + "b" * 64 + ".com",
        "a@" + ".".join(["abcdefghi"] * 30),
        "a" * 64 + "@" + "b" * 63 + "." + "c" * 63 + "." + "d" * 63 + ".com",
    ],
)
def test_invalid(address: str) -> None:
    with pytest.raises(InvalidEmailError):
        slice_email(address)


def test_invalid_is_value_error() -> None:
    with pytest.raises(ValueError):
        slice_email("nope")


@pytest.mark.parametrize("value", [None, 1, b"a@b.com", ["a@b.com"]])
def test_type_error(value: object) -> None:
    with pytest.raises(TypeError):
        slice_email(value)  # type: ignore[arg-type]


def test_frozen() -> None:
    sliced = slice_email("a@b.com")
    with pytest.raises(AttributeError):
        sliced.username = "x"  # type: ignore[misc]
