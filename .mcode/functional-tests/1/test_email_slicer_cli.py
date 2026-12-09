import os
import subprocess
import sys
import pytest

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
BIN = os.path.join(REPO, ".venv", "bin", "email-slicer")
PY = os.path.join(REPO, ".venv", "bin", "python")
VALID_OUT = "Please enter your Email Id:\nYour username is:  avimax37\nYour domain is:  gmail.com\n"
INVALID_OUT = "Please enter your Email Id:\nPlease enter a valid Email Id.\n"


def run(cmd, stdin):
    return subprocess.run(cmd, input=stdin, capture_output=True, text=True, timeout=30, cwd=REPO)


def both():
    return [[BIN], [PY, "-m", "email_slicer"]]


@pytest.mark.parametrize("cmd", both(), ids=["script", "module"])
def test_happy_path(cmd):
    r = run(cmd, "avimax37@gmail.com\n")
    assert r.returncode == 0
    assert r.stdout == VALID_OUT


def test_happy_path_surrounding_whitespace_stripped():
    r = run([BIN], "  avimax37@gmail.com  \n")
    assert r.returncode == 0
    assert r.stdout == VALID_OUT


def test_no_trailing_newline():
    r = run([BIN], "avimax37@gmail.com")
    assert r.returncode == 0 and r.stdout == VALID_OUT


BAD = {
    "no_at": "avimax37gmail.com",
    "multi_at": "a@b@gmail.com",
    "empty_user": "@gmail.com",
    "empty_domain": "avimax37@",
    "inner_ws_user": "avi max@gmail.com",
    "inner_ws_domain": "avimax@gma il.com",
    "no_tld": "avimax37@gmail",
    "empty_label": "avimax37@gmail..com",
    "leading_dot": "avimax37@.com",
    "hyphen_start": "avimax37@-gmail.com",
    "hyphen_end": "avimax37@gmail-.com",
    "bad_char": "avimax37@gm_ail.com",
    "long_label": "a@" + "x" * 64 + ".com",
    "long_local": "x" * 65 + "@gmail.com",
    "long_addr": "a@" + ".".join(["x" * 60] * 5) + ".com",
    "blank": "",
}


@pytest.mark.parametrize("name", list(BAD))
def test_invalid(name):
    r = run([BIN], BAD[name] + "\n")
    assert r.returncode != 0
    assert r.stdout == INVALID_OUT


def test_eof():
    r = run([BIN], "")
    assert r.returncode != 0
    assert r.stdout == INVALID_OUT


def test_boundary_valid_lengths():
    addr = "x" * 64 + "@" + "y" * 63 + ".com"
    r = run([BIN], addr + "\n")
    assert r.returncode == 0
    assert "Your username is:  " + "x" * 64 in r.stdout


def test_library_api():
    code = (
        "from email_slicer import slice_email, SlicedEmail, InvalidEmailError\n"
        "s=slice_email('avimax37@gmail.com'); assert s==SlicedEmail('avimax37','gmail.com')\n"
        "assert issubclass(InvalidEmailError, ValueError)\n"
        "for bad in (None, 5, b'a@b.com'):\n"
        "    try: slice_email(bad)\n"
        "    except TypeError: pass\n"
        "    else: raise SystemExit('no TypeError')\n"
        "try: slice_email('nope')\n"
        "except InvalidEmailError: pass\n"
        "else: raise SystemExit('no InvalidEmailError')\n"
        "print('ok')\n"
    )
    r = run([PY, "-c", code], None)
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == "ok"
