
import re


def check_password_strength(password):

    score = 0
    suggestions = []

    # Common passwords list (basic demonstration list)
    common_passwords = [
        "password",
        "password123",
        "admin123",
        "12345678",
        "qwerty123",
        "welcome123"
    ]

    # 1. Check minimum length
    if len(password) >= 12:
        score += 1
    else:
        suggestions.append(
            "Use at least 12 characters."
        )

    # 2. Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append(
            "Add an uppercase letter."
        )

    # 3. Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append(
            "Add a lowercase letter."
        )

    # 4. Check numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append(
            "Add a number."
        )

    # 5. Check special characters
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        suggestions.append(
            "Add a special character."
        )

    # Check common passwords
    if password.lower() in common_passwords:
        score = min(score, 1)
        suggestions.append(
            "Avoid commonly used passwords."
        )

    # Check repeated characters
    if re.search(r"(.)\1\1", password):
        score = max(0, score - 1)
        suggestions.append(
            "Avoid repeating the same character three times."
        )

    # Check predictable sequences
    predictable_patterns = [
        "123",
        "abc",
        "qwerty",
        "password"
    ]

    if any(
        pattern in password.lower()
        for pattern in predictable_patterns
    ):
        score = max(0, score - 1)
        suggestions.append(
            "Avoid predictable sequences or keyboard patterns."
        )

    # Determine final strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions, score
