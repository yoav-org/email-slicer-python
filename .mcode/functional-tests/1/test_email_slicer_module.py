"""Functional tests for using ``emailSlicer`` as an imported module.

Each test runs a fresh interpreter whose stdin is an open pipe that is never
written to, so any attempt to read input hangs and fails on the timeout.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
ENV = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1"}

# Calls slice_email with input, print, open and the standard streams disabled
# or captured, then reports what it returned and anything it wrote.
PROBE = """
import builtins, contextlib, io, json, sys
from emailSlicer import slice_email

def forbidden(*args, **kwargs):
    raise AssertionError("slice_email performed I/O")

addresses = json.loads(sys.argv[1])
out, err = io.StringIO(), io.StringIO()
real = builtins.input, builtins.print, builtins.open
builtins.input = builtins.print = builtins.open = forbidden
try:
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        results = [slice_email(address) for address in addresses]
finally:
    builtins.input, builtins.print, builtins.open = real
print(json.dumps({
    "results": [
        None if r is None else {"type": type(r).__name__, "items": list(r)}
        for r in results
    ],
    "stdout": out.getvalue(),
    "stderr": err.getvalue(),
}))
"""


def run_python(code, record_property, *args):
    process = subprocess.Popen(
        [sys.executable, "-c", code, *args],
        cwd=REPO,
        env=ENV,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    try:
        process.wait(timeout=30)
        stdout = process.stdout.read().decode("utf-8")
        stderr = process.stderr.read().decode("utf-8")
    finally:
        if process.poll() is None:
            process.kill()
            process.wait()
        process.stdin.close()
        process.stdout.close()
        process.stderr.close()
    record_property("actual_output", stdout)
    record_property("actual_exit_code", process.returncode)
    return process.returncode, stdout, stderr


def probe(addresses, record_property):
    code, stdout, stderr = run_python(PROBE, record_property, json.dumps(addresses))
    assert code == 0, stderr
    report = json.loads(stdout)
    assert report["stdout"] == ""
    assert report["stderr"] == ""
    return report["results"]


def test_import_is_silent_and_does_not_wait(record_property):
    code, stdout, stderr = run_python("import emailSlicer", record_property)
    assert code == 0, stderr
    assert stdout == ""
    assert stderr == ""


def test_slice_email_returns_tuple_split_at_first_at(record_property):
    addresses = [
        "avimax37@gmail.com",
        "a@b@c",
        "@gmail.com",
        "avimax37@",
        "@",
        " a@b ",
    ]
    expected = [
        ["avimax37", "gmail.com"],
        ["a", "b@c"],
        ["", "gmail.com"],
        ["avimax37", ""],
        ["", ""],
        [" a", "b "],
    ]
    results = probe(addresses, record_property)
    assert results == [{"type": "tuple", "items": items} for items in expected]


def test_slice_email_returns_none_without_at(record_property):
    results = probe(["avimax37.gmail.com", "", "   "], record_property)
    assert results == [None, None, None]
