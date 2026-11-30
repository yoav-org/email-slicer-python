import os, subprocess, sys, pytest
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "emailSlicer.py"))
ORIG = os.path.join(os.environ["MCODE_DIR"], "scratch", "orig", "emailSlicer.py")

def run(path, stdin):
    return subprocess.run([sys.executable, path], input=stdin, capture_output=True, text=True, timeout=20)

@pytest.mark.parametrize("inp,expect", [
    ("avimax37@gmail.com\n", "Your username is:  avimax37"),
    ("not-an-email\n", "Please enter a valid Email Id."),
])
def test_matches_original(inp, expect):
    new, old = run(SCRIPT, inp), run(ORIG, inp)
    assert new.returncode == old.returncode == 0
    assert new.stdout == old.stdout
    assert new.stderr == old.stderr
    assert expect in new.stdout

def test_valid_domain():
    assert "Your domain is:  gmail.com" in run(SCRIPT, "avimax37@gmail.com\n").stdout
