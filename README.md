# Password Strength Checker

A beginner-friendly cybersecurity portfolio project that evaluates password strength locally using Python and provides actionable feedback.

## Features

- Length-based scoring from 0 to 4 with Weak, Moderate and Strong ratings.
- Detection of a small sample of common passwords, obvious suffix variants, repeated short patterns and simple sequences.
- Support for passphrases and Unicode input.
- Hidden interactive input; no password is printed, saved by the application or transmitted over a network.
- No third-party dependencies.
- 17 automated unit tests, including boundary cases and CLI privacy behavior.

## Getting started

Requires Python 3.9 or newer.

```bash
git clone https://github.com/ManarCyber/password-strength-checker.git
cd password-strength-checker
python3 password_checker.py
```

Enter a fictional password when prompted. The terminal will not display what you type.

### Example output

For a fictional passphrase such as `violet meadow copper river`:

```text
Password Strength: Strong
Score: 4/4

Use unique passwords and a password manager. Enable MFA where available.
This rating cannot guarantee security or detect all compromised passwords.
```

## How it works

1. Read the password using Python's `getpass` module.
2. Award a point at each length threshold: 8, 12, 15 and 20 characters.
3. Look for common passwords, repeated units and fully sequential strings. An identified pattern caps the score at 1.
4. Return the rating, score and suggestions without exposing the password.

| Score | Rating |
| --- | --- |
| 0–1 | Weak |
| 2–3 | Moderate |
| 4 | Strong |

## Project structure

```text
password-strength-checker/
├── password_checker.py       # Assessment logic and interactive CLI
├── test_password_checker.py  # Automated unit tests
├── README.md                 # Documentation
└── .gitignore                # Git exclusions (if configured)
```

## Testing

```bash
python3 -m unittest -v
```

All 17 tests passed on Python 3.12 during development. Tests cover short and empty inputs, length thresholds, common passwords, repeated and sequential patterns, passphrases, Unicode, hidden-input failure and cancellation. All test credentials are fictional.

## Learning outcomes

This project demonstrates Python functions, conditionals, string processing, defensive input handling, unit testing and technical documentation.

## Security limitations

This educational tool is a heuristic, not a cryptographic entropy estimator or a production password-policy engine. Its small sample list and basic pattern rules cannot detect every weak or compromised password. A Strong result is not a guarantee of security. For real accounts, use unique randomly generated passwords or passphrases, a reputable password manager, and MFA where available.

## Author

Manar Alenezi — Cybersecurity undergraduate | [GitHub profile](https://github.com/ManarCyber)

Developed as a guided learning project with AI-assisted implementation and testing.
