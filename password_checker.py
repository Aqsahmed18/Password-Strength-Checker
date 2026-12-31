"""Password strength checker (skeleton). Complete the TODOs.
Run: python password_checker.py
The password is read with getpass, so it is not shown, and it is never printed or saved.
"""
from getpass import getpass
from pathlib import Path


def load_common(path="common_passwords.txt"):
    """Return a set of common passwords in lower case (lines starting with # are skipped)."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return {line.strip().lower() for line in lines if line.strip() and not line.lstrip().startswith("#")}


def check(password, common):
    """Return (label, score, advice) where advice is a list of specific tips."""
    advice = []
    score = 0
    if password == "":
        return "Weak", 0, ["Enter a password."]
    if password.lower() in common:
        return "Weak", 0, [
            "This password is on the list of ver common passwords"
        ]
    length = len(password)

    if length >= 12:
        score += 2
    elif length >= 8:
        score += 1
    else:
        advice.append("Use atleast 8 characters.")

    if any(ch.islower() for ch in password):
        score += 1
    else:
        advice.append("Add a lowercase letter.")
    if any(ch.isupper() for ch in password):
        score += 1
    else:
        advice.append("Add a uppercase letter.")
    if any(ch.isdigit() for ch in password):
        score += 1
    else:
        advice.append("Add a digit.")
    if any(not ch.isalnum() for ch in password):
        score += 1
    else:
        advice.append("Add a special character.")
    has_repeated_run = any(
        password[i] == password[i + 1] == password[i + 2]
        for i in range(len(password) - 2)
    )

    if has_repeated_run:
        score -= 1
        advice.append(
            "Avoid repeating the same character three or more times in a row."
        )
    if 8 <= length < 12:
        advice.append(
            f"Use at least 12 characters (yours has {length})."
        )
    if score >= 6:
        label = "Strong"
    elif score >= 4:
        label = "Medium"
    else:
        label = "Weak"
    if not advice :
        advice.append("No basic rule is missing; avoid predictable words and patterns.")
    return label, score, advice


def main():
    common = load_common()
    password = getpass("Password (hidden): ")
    label, score, advice = check(password, common)
    print(f"Strength: {label} (score {score})")   # never print the password itself
    for tip in advice:
        print(" -", tip)


if __name__ == "__main__":
    main()
