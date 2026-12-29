<!-- TITLE -->

# Email Slicer Using Python

Email Slicer is a simple tool where the email address is provided as an input and the application returns the username and the domain of the email address as an output. It makes use of the slicing operation in Python.

<!-- BUILT WITH -->

## Built With

![Python][python-shield]

<!-- EXAMPLE -->

## Example

Input:
```
Please enter your Email Id:
avimax37@gmail.com
```

Output:
```
Your username is: avimax37
Your domain is: gmail.com
```

Here we got **`avimax37`** as username and **`gmail.com`** as domain.

<!-- INSTALLATION -->

## Installation

Use the link to download Python.

[![Python][python-shield]][python-url]

Use the link to download PyCharm.

[![PyCharm][pycharm-shield]][pycharm-url]

Use the link to download Visual Studio Code.

[![Visual Studio Code][visual studio code-shield]][visual studio code-url]

<!-- USAGE -->

## Usage

Open Command Prompt or Windows PowerShell to start.

```python
# get into python mode
python

# create a python script
hello.py
print("Hello World")

# go to the file path
cd <file path>

# run the script
python hello.py
```

VS Code or PyCharm can also be used.

<!-- CODE -->

## Code

The program is made of two functions: **`slice_email()`** checks and slices the address, and **`main()`** talks to the user. An email id is valid only if it contains exactly one **`@`**.

```python
def slice_email(email: str) -> tuple[str, str]:
    email = email.strip()
    count = email.count("@")
    if count != 1:
        raise ValueError(f"Please enter a valid Email Id: it must contain exactly one '@' (found {count}).")
```

**`strip()`** removes the spaces, tabs and newlines on both sides of the input string. Spaces inside the address are left as they are.

**`count()`** tells us how many **`@`** characters there are. If there is not exactly one, the function raises a **`ValueError`** that says how many were found.

```python
    username = email[:email.index("@")]     # username value = from 0 to index < @
    domain = email[email.index("@") + 1:]   # domain value = from index > @ to end
    return username, domain
```

Here we slice the string around the **`@`** and return the **`username`** and **`domain`**. The function neither prints nor reads anything, so it can be imported and tested.

```python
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
```

**`main()`** asks for the email with the **`input()`** function, then prints either the result or the rejection message, for example:

```
Please enter a valid Email Id: it must contain exactly one '@' (found 2).
```

```python
if __name__ == "__main__":
    main()
```

This runs **`main()`** only when the file is run as a script, not when it is imported.

Note that this is not full email address validation. The domain format and allowed characters are not checked, and an empty username or domain (such as **`@gmail.com`** or **`user@`**) is accepted.

<!-- LOGIC -->

## Logic

Let's consider the input is **`avimax37@gmail.com`**, so when we write **`email[email.index("@"):]`**, our **`index()`** function will interpret it as **`email[:8]`** as our **`@`** is located at index **8**. Now **`email[:8]`** knows that **`@`** is located at index **8**, so now it will keep the part before index **8** and discard the rest. It will store the stripped value in **`username`**.

This exact same process is followed for **`domain`** also.

<!-- TESTS -->

## Running tests

From the repository root, run:

```
python -m unittest -v
```

Use `python3` if `python` is not on your path.

<!-- LICENSE -->

## License

Distributed under the MIT License. See **`LICENSE.md`** for more information.

<!-- CONTACT -->

## Contact

Avinaba Bera

[![Twitter][twitter-shield]][twitter-url]
[![LinkedIn][linkedin-shield]][linkedin-url]

<!-- PROJECT LINKS -->

## Project Links

[![GitHub][github-shield]][github-url]

<!-- MARKDOWNS -->

[python-shield]: https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54
[python-url]: https://www.python.org/downloads

[pycharm-shield]: https://img.shields.io/badge/pycharm-143?style=for-the-badge&logo=pycharm&logoColor=black&color=black&labelColor=green
[pycharm-url]: https://www.jetbrains.com/pycharm/download/#section=windows

[visual studio code-shield]: https://img.shields.io/badge/Visual%20Studio%20Code-0078d7.svg?style=for-the-badge&logo=visual-studio-code&logoColor=white
[visual studio code-url]: https://code.visualstudio.com/download

[twitter-shield]: https://img.shields.io/badge/Twitter-%231DA1F2.svg?style=for-the-badge&logo=Twitter&logoColor=white
[twitter-url]: https://twitter.com/IainSchneider

[linkedin-shield]: https://img.shields.io/badge/linkedin-%230077B5.svg?style=for-the-badge&logo=linkedin&logoColor=white
[linkedin-url]: https://www.linkedin.com/in/avinaba-bera

[github-shield]: https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white
[github-url]: https://github.com/avimax37/email-slicer-python
Input validation was added in milestone 1.
