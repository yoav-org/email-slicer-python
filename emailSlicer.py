def slice_email(email: str) -> tuple[str, str] | None:
    """Split an email at its first "@" into (username, domain); None if no "@"."""
    index = email.find("@")
    if index == -1:
        return None
    username = email[:index]      # username value = from 0 to index < @
    domain = email[index + 1:]    # domain value = from index > @ to end
    return username, domain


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
