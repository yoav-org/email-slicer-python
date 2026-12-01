def slice_email(email: str) -> tuple[str, str] | None:
    """Split ``email`` at the first ``@``.

    Returns ``(username, domain)``, or ``None`` when there is no ``@``.
    """
    index = email.find("@")
    if index == -1:
        return None
    return email[:index], email[index + 1 :]
