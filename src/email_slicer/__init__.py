"""Email Slicer: split an email address into username and domain."""

from email_slicer.core import InvalidEmailError, SlicedEmail, slice_email

__version__ = "1.0.0"

__all__ = ["InvalidEmailError", "SlicedEmail", "__version__", "slice_email"]
