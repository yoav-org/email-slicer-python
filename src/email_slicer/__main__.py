"""Allow ``python -m email_slicer``."""

import sys

from email_slicer.cli import main

if __name__ == "__main__":
    sys.exit(main())
