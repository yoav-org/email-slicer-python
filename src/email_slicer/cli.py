"""Command line interface."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence

from email_slicer import __version__
from email_slicer.core import InvalidEmailError, slice_email

PROMPT = "Please enter your Email Id:"
INVALID_MESSAGE = "Please enter a valid Email Id."


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="email-slicer",
        description="Split an email address into its username and domain.",
    )
    parser.add_argument("email", nargs="?", help="email address (prompted for if omitted)")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return the process exit code."""
    args = _build_parser().parse_args(argv)
    email: str | None = args.email
    try:
        if email is None:
            print(PROMPT)
            email = input().strip()
        result = slice_email(email)
    except (InvalidEmailError, EOFError):
        print(INVALID_MESSAGE, file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps({"username": result.username, "domain": result.domain}))
    else:
        print("Your username is: ", result.username)
        print("Your domain is: ", result.domain)
    return 0
