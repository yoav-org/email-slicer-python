import pytest

from email_slicer import slice_email


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("avimax37@gmail.com", ("avimax37", "gmail.com")),
        ("a@b@c.com", ("a", "b@c.com")),
        ("@gmail.com", ("", "gmail.com")),
        ("user@", ("user", "")),
        ("@", ("", "")),
        ("no-at-sign", None),
        ("", None),
    ],
)
def test_slice_email(email, expected):
    assert slice_email(email) == expected
