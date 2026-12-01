from email_slicer.core import slice_email


def main() -> None:
    print("Please enter your Email Id:")
    email = input().strip()

    result = slice_email(email)
    if result is not None:
        username, domain = result
        # Two-argument print keeps the original double-space output.
        print("Your username is: ", username)
        print("Your domain is: ", domain)
    else:
        print("Please enter a valid Email Id.")
