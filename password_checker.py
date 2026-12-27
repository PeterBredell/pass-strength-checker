"""Check a password's strength and suggest a random one if it falls short."""

import argparse
import getpass
import hashlib
import secrets
import string
import urllib.request

MIN_LENGTH = 12
GROUPS = {
    "an uppercase letter": string.ascii_uppercase,
    "a lowercase letter": string.ascii_lowercase,
    "a number": string.digits,
    "a special character": string.punctuation,
}


def find_problems(password):
    problems = []
    if len(password) < MIN_LENGTH:
        problems.append(f"shorter than {MIN_LENGTH} characters")
    problems += [
        f"missing {name}"
        for name, characters in GROUPS.items()
        if not any(c in characters for c in password)
    ]
    return problems


def count_breaches(password):
    """How often the password appears in known breaches, from Have I Been Pwned.

    Only the first 5 characters of the SHA-1 hash are sent, so the service
    cannot tell which password was checked.
    """
    digest = hashlib.sha1(password.encode(), usedforsecurity=False).hexdigest().upper()
    request = urllib.request.Request(
        f"https://api.pwnedpasswords.com/range/{digest[:5]}",
        headers={"User-Agent": "password-strength-checker", "Add-Padding": "true"},
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        for line in response.read().decode().splitlines():
            suffix, count = line.split(":")
            if suffix == digest[5:]:
                return int(count)
    return 0


def generate_password(length=16):
    characters = "".join(GROUPS.values())
    while True:
        password = "".join(secrets.choice(characters) for _ in range(length))
        if not find_problems(password):
            return password


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--breaches",
        action="store_true",
        help="also look the password up in known data breaches (needs internet)",
    )
    args = parser.parse_args()

    password = getpass.getpass("Password to check (hidden while you type): ")
    problems = find_problems(password)
    if args.breaches:
        try:
            if count := count_breaches(password):
                problems.append(f"found {count:,} times in known data breaches")
        except OSError as error:
            print(f"Could not check for breaches: {error}")

    if not problems:
        print("No problems found.")
        return
    print("Weak password:")
    for problem in problems:
        print(f"  - {problem}")
    print(f"Suggested password: {generate_password()}")


if __name__ == "__main__":
    main()
