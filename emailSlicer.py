print("Please enter your Email Id:")
email = input().strip()

if email.find("@") == -1:
    print("Please enter a valid Email Id. It must contain '@'.")
elif email.index("@") == 0:
    print("Please enter a valid Email Id. The username before '@' is empty.")
elif email.index("@") == len(email) - 1:
    print("Please enter a valid Email Id. The domain after '@' is empty.")
else:
    username = email[:email.index("@")]     # username value = from 0 to index < @
    domain = email[email.index("@") + 1:]   # domain value = from index > @ to end
    print("Your username is: ", username)
    print("Your domain is: ", domain)

# a valid email id has an @ with a non-empty username before the first @ and a non-empty domain after it
