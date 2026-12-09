"""Email slicer: split an email address into username and domain."""

from email_slicer.slicer import InvalidEmailError, SlicedEmail, slice_email

__all__ = ["InvalidEmailError", "SlicedEmail", "slice_email"]
