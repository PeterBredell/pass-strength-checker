# Password Strength Checker

A command-line Python tool that lists what is weak about a password and suggests a strong random one.

```
$ python password_checker.py --breaches
Password to check (hidden while you type):
Weak password:
  - shorter than 12 characters
  - missing an uppercase letter
  - missing a number
  - missing a special character
  - found 52,373,976 times in known data breaches
Suggested password: |7cF"wq9T_mZ&x2L
```

## Checks

- At least 12 characters
- Uppercase and lowercase letters, a number and a special character
- With `--breaches`: whether it appears in known data breaches, using [Have I Been Pwned](https://haveibeenpwned.com/Passwords)

Suggested passwords have 16 characters and come from Python's `secrets` module.

## Usage

Requires Python 3.9 or newer. There is nothing to install.

```bash
git clone https://github.com/PeterBredell/pass-strength-checker.git
cd pass-strength-checker
python password_checker.py
```

## Privacy

The password is hidden while you type and is never saved. Without `--breaches` nothing leaves your computer. With it, the tool sends the first 5 characters of the password's SHA-1 hash, which thousands of passwords share, and compares the answers on your computer.

## Tests

```bash
python -m unittest
```

## License

[MIT](LICENSE)
