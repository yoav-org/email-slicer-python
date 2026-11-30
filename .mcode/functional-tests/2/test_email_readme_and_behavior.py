import os, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SCRIPT = os.path.join(ROOT, "emailSlicer.py")

def run(stdin):
    return subprocess.run([sys.executable, SCRIPT], input=stdin, capture_output=True, text=True, timeout=20)

def test_slice_email_valid():
    r = run("avimax37@gmail.com\n")
    assert r.returncode == 0
    assert "Your username is:  avimax37" in r.stdout
    assert "Your domain is:  gmail.com" in r.stdout

def test_slice_email_invalid():
    r = run("not-an-email\n")
    assert r.returncode == 0
    assert "Please enter a valid Email Id." in r.stdout

def test_readme_references_existing_function():
    readme = open(os.path.join(ROOT, "README.md")).read()
    assert "`slice_email`" in readme
    r = subprocess.run([sys.executable, "-c",
        "import emailSlicer as m;f=m.slice_email;print(callable(f), bool(f.__doc__))"],
        cwd=ROOT, capture_output=True, text=True, timeout=20)
    assert r.stdout.strip() == "True True", r.stderr
