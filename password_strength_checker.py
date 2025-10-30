# password_strength_checker.py
# 🔒 Hacktoberfest 2025 Contribution
# An advanced password strength checker using regex and scoring logic

import re

def password_strength(password: str) -> str:
    """Evaluate password strength and return feedback."""
    score = 0

    # Length criteria
    if len(password) >= 8:
        score += 2
    elif len(password) >= 5:
        score += 1

    # Uppercase and lowercase
    if re.search(r"[A-Z]", password) and re.search(r"[a-z]", password):
        score += 2

    # Digits
    if re.search(r"[0-9]", password):
        score += 2

    # Special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 2

    # No spaces
    if " " not in password:
        score += 1

    # Feedback based on score
    if score >= 8:
        return "🟢 Strong password!"
    elif score >= 5:
        return "🟡 Medium password – add more symbols or length."
    else:
        return "🔴 Weak password – use uppercase, digits, and special symbols."


def main():
    print("==========================================")
    print("  🔐 Advanced Password Strength Checker  ")
    print("==========================================\n")

    password = input("Enter your password: ")
    print(password_strength(password))


if __name__ == "__main__":
    main()
