import sys

INVALID_MESSAGE = "Please enter a valid Email Id."


def slice_email(email):
    """Return (username, domain) for a valid email address, else raise ValueError."""
    email = email.strip()
    if email.count("@") != 1:
        raise ValueError("Email must contain exactly one '@'")
    if any(ch.isspace() for ch in email):
        raise ValueError("Email must not contain whitespace")

    username, domain = email.split("@")
    if not username:
        raise ValueError("Username must not be empty")
    if not domain:
        raise ValueError("Domain must not be empty")
    if "." not in domain or not all(domain.split(".")):
        raise ValueError("Domain must contain a dot and non-empty labels")
    return username, domain


def main():
    print("Please enter your Email Id:")
    try:
        username, domain = slice_email(input())
    except ValueError:
        print(INVALID_MESSAGE)
        sys.exit(1)
    print("Your username is: ", username)
    print("Your domain is: ", domain)


if __name__ == "__main__":
    main()
