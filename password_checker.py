"""Local, rule-based password strength checker for educational use."""

import warnings
from getpass import GetPassWarning, getpass

# A deliberately small sample list, not a comprehensive breach database.
COMMON_PASSWORDS = {
    "password", "password123", "123456", "12345678", "123456789",
    "qwerty", "qwerty123", "letmein", "admin", "welcome",
    "iloveyou", "abc123", "changeme", "password1",
}
SEQUENCES = ("abcdefghijklmnopqrstuvwxyz", "0123456789", "qwertyuiop")


def has_repeated_pattern(value: str) -> bool:
    """Return True when the entire password repeats a short unit."""
    return any(
        len(value) % size == 0 and value == value[:size] * (len(value) // size)
        for size in range(1, min(6, len(value) // 2) + 1)
    )


def check_password(password: str) -> tuple[str, int, list[str]]:
    """Return a heuristic rating, score (0-4), and improvement tips."""
    size = len(password)
    normalized = password.casefold()
    feedback = []

    # Length is the main signal; character-class rules are not mandatory.
    score = sum(size >= minimum for minimum in (8, 12, 15, 20))
    if size < 15:
        feedback.append("Choose a longer password or passphrase (15+ characters).")
    elif size < 20:
        feedback.append("Consider using 20+ characters for a greater margin.")

    common = (
        normalized in COMMON_PASSWORDS
        or normalized.rstrip("0123456789!@#$%^&*._-") in COMMON_PASSWORDS
    )
    repeated = has_repeated_pattern(normalized)
    sequential = size >= 4 and any(
        normalized in sequence or normalized in sequence[::-1]
        for sequence in SEQUENCES
    )

    if common:
        feedback.append("Avoid common passwords and obvious variants.")
    if repeated:
        feedback.append("Avoid repeating the same short pattern.")
    if sequential:
        feedback.append("Avoid simple alphabetical, numeric or keyboard sequences.")

    if not password or not password.strip():
        score = 0
        feedback.append("Enter a non-blank password.")
    elif common or repeated or sequential:
        score = min(score, 1)

    strength = "Weak" if score <= 1 else "Moderate" if score <= 3 else "Strong"
    return strength, score, feedback


def main() -> None:
    """Read a password without echoing it and print only the assessment."""
    print("=== Password Strength Checker ===")
    print("Educational estimate; use a fictional password for demonstrations.")
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", GetPassWarning)
            password = getpass("Enter a password: ")
    except (EOFError, KeyboardInterrupt, GetPassWarning):
        print("\nNo secure interactive input available or input cancelled.")
        return

    strength, score, feedback = check_password(password)
    print(f"\nPassword Strength: {strength}")
    print(f"Score: {score}/4")
    if feedback:
        print("\nSecurity Recommendations:")
        for tip in feedback:
            print(f"- {tip}")
    print("\nUse unique passwords and a password manager. Enable MFA where available.")
    print("This rating cannot guarantee security or detect all compromised passwords.")


if __name__ == "__main__":
    main()
