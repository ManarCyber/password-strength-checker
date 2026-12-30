"""Automated tests using fictional passwords only."""

import io
import unittest
from contextlib import redirect_stdout
from getpass import GetPassWarning
from unittest.mock import patch

from password_checker import check_password, main


class PasswordCheckerTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(check_password("")[:2], ("Weak", 0))

    def test_spaces_only(self):
        self.assertEqual(check_password(" " * 24)[:2], ("Weak", 0))

    def test_short(self):
        self.assertEqual(check_password("aB!7")[:2], ("Weak", 0))

    def test_eight_characters(self):
        self.assertEqual(check_password("aB!7rTm9")[:2], ("Weak", 1))

    def test_twelve_characters(self):
        self.assertEqual(check_password("aB!7rTm9xZ2q")[:2], ("Moderate", 2))

    def test_fifteen_characters(self):
        self.assertEqual(check_password("aB!7rTm9xZ2qV4n")[:2], ("Moderate", 3))

    def test_twenty_characters(self):
        self.assertEqual(check_password("aB!7rTm9xZ2qV4n$K8sL")[:2], ("Strong", 4))

    def test_passphrase_without_symbols(self):
        self.assertEqual(check_password("violet meadow copper river")[:2], ("Strong", 4))

    def test_common_case_insensitive(self):
        self.assertIn("Avoid common passwords", " ".join(check_password("PASSWORD")[2]))

    def test_common_with_long_suffix(self):
        self.assertEqual(check_password("Password123456789012345!")[0], "Weak")

    def test_repeated_pattern(self):
        self.assertEqual(check_password("abc!" * 6)[0], "Weak")

    def test_forward_sequence(self):
        self.assertEqual(check_password("abcdefghijklmnopqrst")[0], "Weak")

    def test_reverse_sequence(self):
        self.assertEqual(check_password("zyxwvutsrqponmlkjihg")[0], "Weak")

    def test_unicode_passphrase(self):
        self.assertEqual(check_password("سماء زرقاء وجبال خضراء ونهر")[:2], ("Strong", 4))

    def test_cli_never_prints_password(self):
        example = "violet meadow copper river"
        output = io.StringIO()
        with patch("password_checker.getpass", return_value=example):
            with redirect_stdout(output):
                main()
        self.assertIn("Password Strength: Strong", output.getvalue())
        self.assertNotIn(example, output.getvalue())

    def test_cli_handles_unavailable_hidden_input(self):
        output = io.StringIO()
        with patch("password_checker.getpass", side_effect=GetPassWarning):
            with redirect_stdout(output):
                main()
        self.assertIn("No secure interactive input", output.getvalue())

    def test_cli_handles_cancel(self):
        output = io.StringIO()
        with patch("password_checker.getpass", side_effect=KeyboardInterrupt):
            with redirect_stdout(output):
                main()
        self.assertIn("cancelled", output.getvalue())


if __name__ == "__main__":
    unittest.main()
