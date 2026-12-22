import subprocess, sys, pathlib

SCRIPT = pathlib.Path(__file__).resolve().parents[3] / "emailSlicer.py"


def run(stdin, *args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], input=stdin,
                          capture_output=True, text=True, timeout=30)


def test_valid_email():
    r = run("john@example.com\n")
    assert r.returncode == 0
    assert r.stdout == ("Please enter your Email Id:\n"
                        "Your username is:  john\nYour domain is:  example.com\n")


def test_no_at_invalid():
    r = run("notanemail\n")
    assert r.returncode == 0
    assert r.stdout == "Please enter your Email Id:\nPlease enter a valid Email Id.\n"


def test_multiple_at_splits_first():
    r = run("a@b@c.com\n")
    assert "Your username is:  a\n" in r.stdout
    assert "Your domain is:  b@c.com\n" in r.stdout


def test_empty_username_and_domain_accepted():
    r = run("@\n")
    assert r.stdout.endswith("Your username is:  \nYour domain is:  \n")


def test_whitespace_stripped():
    r = run("   bob@x.org  \n")
    assert "Your username is:  bob\n" in r.stdout
    assert "Your domain is:  x.org\n" in r.stdout


def test_empty_input_invalid():
    r = run("\n")
    assert "Please enter a valid Email Id." in r.stdout


def test_eof_errors_nonzero():
    r = run("")
    assert r.returncode != 0


def test_import_does_not_prompt():
    r = subprocess.run([sys.executable, "-c",
        "import emailSlicer as e; print(e.slice_email('a@b'), e.slice_email('x'))"],
        cwd=str(SCRIPT.parent), input="", capture_output=True, text=True, timeout=30)
    assert r.returncode == 0
    assert r.stdout == "('a', 'b') None\n"
