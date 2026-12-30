def slice_email(email):
    if not email:
        raise ValueError("Please enter a valid Email Id: the input is empty.")
    if email.count("@") != 1:
        raise ValueError("Please enter a valid Email Id: it must contain exactly one '@'.")
    username = email[:email.index("@")]     # username value = from 0 to index < @
    domain = email[email.index("@") + 1:]   # domain value = from index > @ to end
    return username, domain


def main():
    print("Please enter your Email Id:")
    try:
        email = input().strip()
    except (EOFError, RuntimeError):  # RuntimeError: stdin is fully closed
        email = ""

    try:
        username, domain = slice_email(email)
    except ValueError as error:
        print(error)
    else:
        print("Your username is: ", username)
        print("Your domain is: ", domain)


if __name__ == "__main__":
    main()
