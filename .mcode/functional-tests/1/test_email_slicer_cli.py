import os
import subprocess
import sys

import pytest

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SCRIPT = os.path.join(REPO, "emailSlicer.py")


def run_cli(stdin):
    return subprocess.run([sys.executable, SCRIPT], input=stdin, capture_output=True,
                          text=True, timeout=30, cwd=REPO)


class TestHappyPath:
    def test_readme_example(self):
        r = run_cli("avimax37@gmail.com\n")
        assert r.returncode == 0
        assert r.stdout == ("Please enter your Email Id:\n"
                            "Your username is:  avimax37\n"
                            "Your domain is:  gmail.com\n")

    def test_strips_surrounding_whitespace(self):
        r = run_cli("   avimax37@gmail.com \t\n")
        assert r.returncode == 0
        assert "Your username is:  avimax37\n" in r.stdout
        assert "Your domain is:  gmail.com\n" in r.stdout

    def test_no_trailing_newline(self):
        r = run_cli("a@b.co")
        assert r.returncode == 0
        assert "Your username is:  a\n" in r.stdout
        assert "Your domain is:  b.co\n" in r.stdout


@pytest.mark.parametrize("value", [
    "avimaxgmail.com", "a@b@c.com", "@gmail.com", "user@", "@", "a b@c.com", "a@b c.com", "",
])
def test_invalid_inputs(value):
    r = run_cli(value + "\n")
    assert r.returncode == 0
    assert r.stdout == "Please enter your Email Id:\nPlease enter a valid Email Id.\n"
    assert "username" not in r.stdout


def test_slice_email_function_contract():
    r = subprocess.run([sys.executable, "-c", """
import emailSlicer as e
assert e.slice_email('a@b.com') == ('a','b.com')
for bad, exc in [(None,TypeError),(5,TypeError),('x',ValueError),('a@b@c',ValueError),('@b',ValueError),('a@',ValueError),('a @b',ValueError)]:
    try: e.slice_email(bad)
    except exc: pass
    else: raise SystemExit('no raise for %r' % (bad,))
print('ok')
"""], capture_output=True, text=True, cwd=REPO, timeout=30)
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip() == "ok"
