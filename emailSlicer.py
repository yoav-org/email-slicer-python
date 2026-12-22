def slice_email(email: str) -> tuple[str, str] | None:
    """Split an email address at its first "@" into (username, domain).

    Returns None when the address contains no "@".
    """
    username, separator, domain = email.partition("@")
    if not separator:
        return None
    return username, domain


def main() -> None:
    print("Please enter your Email Id:")
    email = input().strip()

    parts = slice_email(email)
    if parts is not None:
        username, domain = parts
        # The original printed with print's default separator, hence two spaces.
        print(f"Your username is:  {username}")
        print(f"Your domain is:  {domain}")
    else:
        print("Please enter a valid Email Id.")


if __name__ == "__main__":
    main()
# UC-207 ckm-52d1
