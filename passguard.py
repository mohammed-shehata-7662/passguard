import getpass
import math
import os
import re
import string

COMMON_FILE = os.path.join(os.path.dirname(__file__), "common.txt")


def check_length(pw):
    if len(pw) >= 12:
        return 2
    if len(pw) >= 8:
        return 1
    return 0


def check_lowercase(pw):
    return 1 if any(c.islower() for c in pw) else 0


def check_uppercase(pw):
    return 1 if any(c.isupper() for c in pw) else 0


def check_digit(pw):
    return 1 if any(c.isdigit() for c in pw) else 0


def check_symbol(pw):
    return 1 if any(c in string.punctuation for c in pw) else 0


def calculate_entropy(pw):
    if not pw:
        return 0.0

    pool_size = 0
    if any(c.islower() for c in pw):
        pool_size += 26
    if any(c.isupper() for c in pw):
        pool_size += 26
    if any(c.isdigit() for c in pw):
        pool_size += 10
    if any(c in string.punctuation for c in pw):
        pool_size += len(string.punctuation)

    if pool_size == 0:
        return 0.0

    return round(len(pw) * math.log2(pool_size), 1)


def load_common_words(path=COMMON_FILE):
    with open(path, "r", encoding="utf-8") as file:
        return [line.strip().lower() for line in file if line.strip()]


def has_common_word(pw, common_words=None):
    if common_words is None:
        common_words = load_common_words()
    lower_pw = pw.lower()
    return any(word in lower_pw for word in common_words)


def has_repeated_chars(pw):
    return re.search(r"(.)\1{2,}", pw) is not None


def has_year(pw):
    return re.search(r"(19|20)\d{2}", pw) is not None


def get_strength(score):
    if score <= 2:
        return "Weak"
    if score <= 4:
        return "Medium"
    return "Strong"


def evaluate_password(pw):
    length_score = check_length(pw)
    lower_score = check_lowercase(pw)
    upper_score = check_uppercase(pw)
    digit_score = check_digit(pw)
    symbol_score = check_symbol(pw)

    total_score = length_score + lower_score + upper_score + digit_score + symbol_score
    entropy = calculate_entropy(pw)
    tips = []

    if length_score == 0:
        tips.append("Use at least 8 characters (12+ is best).")
    elif length_score == 1:
        tips.append("Make it at least 12 characters for a stronger password.")
    if lower_score == 0:
        tips.append("Add at least one lowercase letter.")
    if upper_score == 0:
        tips.append("Add at least one uppercase letter.")
    if digit_score == 0:
        tips.append("Add at least one digit.")
    if symbol_score == 0:
        tips.append("Add at least one symbol.")

    if has_common_word(pw):
        total_score -= 2
        tips.append("Avoid common words, passwords, or keyboard sequences.")
    if has_repeated_chars(pw):
        total_score -= 2
        tips.append("Avoid repeated characters like 'aaa' or '111'.")
    if has_year(pw):
        total_score -= 2
        tips.append("Avoid years like '2024' or '2004'.")

    total_score = max(0, total_score)
    strength = get_strength(total_score)

    return total_score, strength, entropy, tips


def main():
    password = getpass.getpass("Enter a password to check: ")
    total_score, strength, entropy, tips = evaluate_password(password)

    print(f"Score: {total_score}/6")
    print(f"Strength: {strength}")
    print(f"Estimated entropy: {entropy} bits")

    if tips:
        print("Tips:")
        for tip in tips:
            print(f"- {tip}")


if __name__ == "__main__":
    main()
