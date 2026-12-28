def slice_email(email: str) -> tuple[str, str]:
    """Validate an email address and return its username and domain."""
    if email.count("@") != 1:
        raise ValueError('expected exactly one "@"')
    if any(char.isspace() for char in email):
        raise ValueError("whitespace is not allowed")

    username = email[:email.index("@")]     # username value = from 0 to index < @
    domain = email[email.index("@") + 1:]   # domain value = from index > @ to end

    if not username or not domain:
        raise ValueError("username and domain must not be empty")
    if "." not in domain:
        raise ValueError('domain must contain a "."')
    if "" in domain.split("."):
        raise ValueError("domain must not have an empty label")
    return username, domain


def main() -> None:
    """Prompt for an email address and print its username and domain."""
    print("Please enter your Email Id:")
    try:
        email = input().strip()
    except EOFError:
        print("Please enter a valid Email Id.")
        return

    try:
        username, domain = slice_email(email)
    except ValueError:
        print("Please enter a valid Email Id.")
    else:
        print("Your username is: ", username)
        print("Your domain is: ", domain)


if __name__ == "__main__":
    main()
