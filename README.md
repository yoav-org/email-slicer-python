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

The script is split into two functions. **`slice_email()`** validates the email and slices it, while **`main()`** takes care of the input and the output.

So at first we are going to ask the user to enter the email that is to be sliced.

```python
def main() -> None:
    """Prompt for an email address and print its username and domain."""
    print("Please enter your Email Id:")
    try:
        email = input().strip()
    except EOFError:
        print("Please enter a valid Email Id.")
        return
```

Here, as usual, we are making use of the **`input()`** function to get the input from the user in form of a string. We will store this input string in **`email`** variable.

Also we are making use of the **`strip()`** function. **`strip()`** function will remove any additional & unwanted spacing on both sides of the input string. So that we can make sure that we have only the email in the input and not any unwanted spaces.

If the input ends before anything is entered, **`input()`** raises **`EOFError`** and we print the warning message.

```python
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
```

Here we check the email and slice it into **`username`** and **`domain`**. An email is accepted only if all of these rules hold, otherwise a **`ValueError`** is raised:

- It contains exactly one **`@`**.
- The username and the domain are both non-empty.
- It contains no whitespace (spaces on both sides of the input are already stripped).
- The domain contains at least one **`.`** and has no empty label (no leading dot, trailing dot or **`..`**).

This is a practical check and not full email standard (RFC 5322) validation. It also does not confirm that the mailbox exists.

Now, we print the **`username`** and **`domain`** to show the result. If the email was rejected, we print a warning message instead.

```python
    try:
        username, domain = slice_email(email)
    except ValueError:
        print("Please enter a valid Email Id.")
    else:
        print("Your username is: ", username)
        print("Your domain is: ", domain)
```

Finally, **`main()`** is called only when the script is run directly, so importing it does not ask for any input.

```python
if __name__ == "__main__":
    main()
```

<!-- LOGIC -->

## Logic

Let's consider the input is **`avimax37@gmail.com`**, so when we write **`email[:email.index("@")]`**, our **`index()`** function will interpret it as **`email[:8]`** as our **`@`** is located at index **8**. Now **`email[:8]`** knows that **`@`** is located at index **8**, so now it will keep the part before index **8** and discard the rest. It will store the stripped value in **`username`**.

This exact same process is followed for **`domain`** also.

<!-- RUNNING TESTS -->

## Running Tests

The tests need Python **3.11** or later and nothing else. Run this command from the repo root:

```
python -m unittest -v
```

On some systems, such as most Linux and macOS installations, you may need to use **`python3`** instead of **`python`**.

The tests are in **`test_emailSlicer.py`**.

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
