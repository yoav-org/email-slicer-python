def slice_email(email: str) -> tuple[str, str] | None:
    """Split an email at its first "@" into (username, domain); None if there is no "@"."""
    at = email.find("@")
    if at == -1:
        return None
    return email[:at], email[at + 1:]


def main() -> None:
    print("Please enter your Email Id:")
    email = input().strip()

    result = slice_email(email)
    if result is not None:
        username, domain = result
        print("Your username is: ", username)
        print("Your domain is: ", domain)
    else:
        print("Please enter a valid Email Id.")


if __name__ == "__main__":
    main()
