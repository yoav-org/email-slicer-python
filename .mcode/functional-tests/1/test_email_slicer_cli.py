import subprocess, sys, pathlib
import pytest

REPO = pathlib.Path(__file__).resolve().parents[3]
BASELINE = "9913c2c"


@pytest.fixture(scope="module")
def original(tmp_path_factory):
    src = subprocess.run(["git", "show", f"{BASELINE}:emailSlicer.py"], cwd=REPO,
                         capture_output=True, text=True, check=True).stdout
    p = tmp_path_factory.mktemp("orig") / "emailSlicer.py"
    p.write_text(src)
    return p


def run(script, stdin):
    r = subprocess.run([sys.executable, str(script)], input=stdin,
                       capture_output=True, text=True, timeout=30)
    return r.returncode, r.stdout, r.stderr.strip().splitlines()[-1:] if r.stderr else []


CASES = {
    "valid": ("a@b.com\n", "HAPPY_PATH"),
    "no_at": ("plainaddress\n", "INVALID_ARGS"),
    "empty_line": ("\n", "BOUNDARY"),
    "multi_at": ("a@b@c.com\n", "BOUNDARY"),
    "whitespace": ("   a@b.com \t\n", "BOUNDARY"),
    "inner_space": ("a b@c d.com\n", "BOUNDARY"),
    "leading_at": ("@b.com\n", "BOUNDARY"),
    "trailing_at": ("a@\n", "BOUNDARY"),
    "only_at": ("@\n", "BOUNDARY"),
    "no_newline": ("a@b.com", "BOUNDARY"),
    "empty_stdin": ("", "BOUNDARY"),
    "unicode": ("üser@dömain.com\n", "BOUNDARY"),
}


@pytest.mark.parametrize("name", CASES)
def test_matches_original(original, name):
    stdin = CASES[name][0]
    target = run(REPO / "emailSlicer.py", stdin)
    base = run(original, stdin)
    assert target == base
    print(repr(target))


def test_expected_valid_output():
    code, out, _ = run(REPO / "emailSlicer.py", "a@b.com\n")
    assert code == 0
    assert out == "Please enter your Email Id:\nYour username is:  a\nYour domain is:  b.com\n"


def test_empty_stdin_eoferror():
    code, out, err = run(REPO / "emailSlicer.py", "")
    assert code == 1 and out == "Please enter your Email Id:\n" and "EOFError" in err[0]
