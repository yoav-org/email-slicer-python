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

Run the script from the repository root (Python 3.12, standard library only; no install step):

```
python emailSlicer.py
```

Enter an email address when prompted.

### Validation rules

After surrounding whitespace is stripped, the address must:

- contain exactly one `@`
- have a non-empty username and a non-empty domain
- have a domain containing a dot, with no empty labels (`a..com`, `.com` and `example.` are rejected)
- contain no whitespace inside the address

Invalid input prints `Please enter a valid Email Id.` and exits with a non-zero status.

Valid examples: `avimax37@gmail.com`, `me+tag@example.com`, `a@b.co`, `me@mail.example.co.uk`

Invalid examples: `userexample.com`, `a@b@example.com`, `@example.com`, `user@`, `user@localhost`, `us er@example.com`, an empty string

### Running the tests

```
python -m unittest discover -s tests
```

<!-- CODE -->

## Code

`emailSlicer.py` has three parts:

```python
def slice_email(email):
```

A pure function: it strips the input, validates it using plain string checks, and returns `(username, domain)`. It raises `ValueError` for invalid input. Importing the module has no side effects.

```python
def main():
```

Handles the I/O: it prompts for the email, calls `slice_email()`, and prints the username and domain. On `ValueError` it prints `Please enter a valid Email Id.` and calls `sys.exit(1)`.

```python
if __name__ == "__main__":
    main()
```

`main()` only runs when the file is executed as a script. Tests live in `tests/test_email_slicer.py`.

<!-- LOGIC -->

## Logic

Let's consider the input is **`avimax37@gmail.com`**, so when we write **`email[email.index("@"):]`**, our **`index()`** function will interpret it as **`email[:8]`** as our **`@`** is located at index **8**. Now **`email[:8]`** knows that **`@`** is located at index **8**, so now it will keep the part before index **8** and discard the rest. It will store the stripped value in **`username`**.

This exact same process is followed for **`domain`** also.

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
