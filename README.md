# Password Strength Checker

A command-line Python tool that checks a password and suggests a strong random one if it falls short.

## Checks

- At least 12 characters
- Uppercase and lowercase letters, a number and a special character
- Not on a list of common passwords

Suggested passwords are 16 characters long and generated with Python's `secrets` module.

## Usage

Requires Python 3. There is nothing to install.

```bash
git clone https://github.com/PeterBredell/pass-strength-checker.git
cd pass-strength-checker
python pass.py
```

The password is visible on screen as you type it. It is not saved or sent anywhere.
