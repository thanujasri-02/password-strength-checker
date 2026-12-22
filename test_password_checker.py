
import unittest

from password_checker import check_password_strength


class TestPasswordChecker(unittest.TestCase):

    # Test weak password
    def test_weak_password(self):
        strength, suggestions, score = check_password_strength("hello")
        self.assertEqual(strength, "Weak")

    # Test strong password
    def test_strong_password(self):
        strength, suggestions, score = check_password_strength(
            "BlueSky!River92"
        )
        self.assertEqual(strength, "Strong")

    # Test common password
    def test_common_password(self):
        strength, suggestions, score = check_password_strength(
            "password123"
        )
        self.assertEqual(strength, "Weak")

    # Test predictable sequence
    def test_predictable_password(self):
        strength, suggestions, score = check_password_strength(
            "Abc123456789!"
        )
        self.assertNotEqual(strength, "Strong")

    # Test repeated characters
    def test_repeated_characters(self):
        strength, suggestions, score = check_password_strength(
            "AAAAAA123456!"
        )
        self.assertTrue(
            any("repeating" in item.lower() for item in suggestions)
        )


if __name__ == "__main__":
    unittest.main()
