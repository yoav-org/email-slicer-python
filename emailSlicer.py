def slice_email(email: str) -> tuple[str, str]:
    email = email.strip()
    count = email.count("@")
    if count != 1:
        raise ValueError(f"Please enter a valid Email Id: it must contain exactly one '@' (found {count}).")
    username = email[:email.index("@")]     # username value = from 0 to index < @
    domain = email[email.index("@") + 1:]   # domain value = from index > @ to end
    return username, domain


def main() -> None:
    print("Please enter your Email Id:")
    email = input()
    try:
        username, domain = slice_email(email)
    except ValueError as error:
        print(error)
        return
    print("Your username is: ", username)
    print("Your domain is: ", domain)


if __name__ == "__main__":
    main()
