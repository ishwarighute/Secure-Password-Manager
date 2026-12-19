import secrets
import string
import re


def generate_password(length=16):
    characters = string.ascii_letters + string.digits + "!@#$%^&*"

    while True:
        password = ''.join(
            secrets.choice(characters)
            for _ in range(length)
        )

        if (
            re.search(r"[A-Z]", password)
            and re.search(r"[a-z]", password)
            and re.search(r"[0-9]", password)
            and re.search(r"[!@#$%^&*]", password)
        ):
            return password


def validate_password(password):
    if len(password) < 8:
        return False

    if not re.search(r"[A-Z]", password):
        return False

    if not re.search(r"[a-z]", password):
        return False

    if not re.search(r"[0-9]", password):
        return False

    return True


def mask_password(password):
    return "*" * len(password)