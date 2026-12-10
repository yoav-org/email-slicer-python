print("Please enter your Email Id:")
email = input().strip().lower()

if email.count("@") == 1:
    username, domain = email.split("@")
    print("Your username is: ", username)
    print("Your domain is: ", domain)
    print("Your TLD is: ", domain.rsplit(".", 1)[-1])
else:
    print("Please enter a valid Email Id.")

# exactly one @ means a valid email id, otherwise invalid
