
import string
from getpass import getpass


def check_password(password):
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 1
    else:
        feedback.append("Use at least 12 characters.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        feedback.append("Add special characters.")

    if len(password) < 8 or score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    return strength, score, feedback


def main():
    print("=== Password Strength Checker ===")
    password = getpass("Enter a password: ")

    strength, score, feedback = check_password(password)

    print(f"\nPassword Strength: {strength}")
    print(f"Score: {score}/5")

    if feedback:
        print("\nSecurity Recommendations:")
        for tip in feedback:
            print(f"- {tip}")

    print("\nUse unique passwords for every account.")


if __name__ == "__main__":
    main()
