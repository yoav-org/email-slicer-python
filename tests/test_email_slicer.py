import pytest

from emailSlicer import main, slice_email


def test_slice_valid():
    assert slice_email("avimax37@gmail.com") == ("avimax37", "gmail.com")


@pytest.mark.parametrize(
    "bad",
    [
        "avimax37gmail.com",
        "a@b@c.com",
        "@gmail.com",
        "avimax37@",
        "@",
        "",
        "avi max@gmail.com",
        " avimax37@gmail.com",
        "avimax37@gmail.com\n",
    ],
)
def test_slice_invalid_raises_value_error(bad):
    with pytest.raises(ValueError):
        slice_email(bad)


@pytest.mark.parametrize("bad", [None, 42, b"a@b.com", ["a@b.com"]])
def test_slice_non_str_raises_type_error(bad):
    with pytest.raises(TypeError):
        slice_email(bad)


def test_main_valid(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda: "  avimax37@gmail.com  ")
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\n"
        "Your username is:  avimax37\n"
        "Your domain is:  gmail.com\n"
        "Thanks for using Email Slicer\n"
    )


@pytest.mark.parametrize("bad", ["nope", "a@b@c", "@x.com", "x@", ""])
def test_main_invalid(monkeypatch, capsys, bad):
    monkeypatch.setattr("builtins.input", lambda: bad)
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\nPlease enter a valid Email Id.\n"
        "Thanks for using Email Slicer\n"
    )
