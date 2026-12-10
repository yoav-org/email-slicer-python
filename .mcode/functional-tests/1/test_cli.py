import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
EXE = os.path.join(ROOT, ".venv", "bin", "email-slicer")

def run(args, stdin=None, cmd=None):
    return subprocess.run(
        cmd or [EXE, *args],
        input=stdin,
        capture_output=True,
        text=True,
        cwd=ROOT,
        timeout=30,
    )

def test_arg_happy():
    r = run(["john.doe@example.com"])
    assert r.returncode == 0
    assert r.stdout == "Your username is:  john.doe\nYour domain is:  example.com\n"

def test_prompt_stdin():
    r = run([], stdin="a@b.com\n")
    assert r.returncode == 0
    assert "Please enter your Email Id:" in r.stdout
    assert "Your username is:  a\nYour domain is:  b.com\n" in r.stdout

def test_json():
    r = run(["--json", "john.doe@example.com"])
    assert r.returncode == 0
    assert r.stdout.strip() == '{"username": "john.doe", "domain": "example.com"}'

def test_invalid_exit_2():
    r = run(["not-an-email"])
    assert r.returncode == 2
    assert "Please enter a valid Email Id." in r.stderr
    assert r.stdout == ""

def test_version():
    r = run(["--version"])
    assert r.returncode == 0 and "1.0.0" in r.stdout

def test_python_m_and_shim():
    r = run(None, cmd=[sys.executable, "-m", "email_slicer", "x@y.org"])
    r2 = run(None, cmd=[sys.executable, os.path.join(ROOT, "emailSlicer.py"), "x@y.org"])
    assert r.returncode == 0 and r2.returncode == 0
    assert r.stdout == r2.stdout == "Your username is:  x\nYour domain is:  y.org\n"
