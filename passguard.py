import getpass
import string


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


def get_strength(score):
    if score <= 2:
        return "Weak"
    if score <= 4:
        return "Medium"
    return "Strong"


def main():
    password = getpass.getpass("Enter a password to check: ")

    length_score = check_length(password)
    lower_score = check_lowercase(password)
    upper_score = check_uppercase(password)
    digit_score = check_digit(password)
    symbol_score = check_symbol(password)

    total_score = length_score + lower_score + upper_score + digit_score + symbol_score
    strength = get_strength(total_score)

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

    print(f"Score: {total_score}/6")
    print(f"Strength: {strength}")

    if tips:
        print("Tips:")
        for tip in tips:
            print(f"- {tip}")


if __name__ == "__main__":
    main()
