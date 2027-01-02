from passguard import (
    calculate_entropy,
    evaluate_password,
    has_common_word,
    has_repeated_chars,
    has_year,
)


def test_weak_password():
    score, strength, entropy, tips = evaluate_password("abc123")
    assert score == 0
    assert strength == "Weak"
    assert entropy > 0
    assert "Avoid common words, passwords, or keyboard sequences." in tips


def test_medium_password():
    score, strength, entropy, tips = evaluate_password("Abcdef12")
    assert score == 4
    assert strength == "Medium"
    assert entropy > 0
    assert "Add at least one symbol." in tips


def test_strong_password():
    score, strength, entropy, tips = evaluate_password("MyStr0ng!Pass")
    assert score == 6
    assert strength == "Strong"
    assert entropy > 60
    assert tips == []


def test_empty_password():
    score, strength, entropy, tips = evaluate_password("")
    assert score == 0
    assert strength == "Weak"
    assert entropy == 0.0
    assert len(tips) == 5


def test_entropy_increases_with_length_and_variety():
    short_entropy = calculate_entropy("abc")
    long_entropy = calculate_entropy("MyStr0ng!Pass")
    assert long_entropy > short_entropy


def test_common_word_detected_case_insensitive():
    assert has_common_word("MyPassword!1") is True
    assert has_common_word("MyStr0ng!Pass") is False


def test_password_2024_flagged_for_common_word_and_year():
    score, strength, entropy, tips = evaluate_password("Password2024!")
    assert has_common_word("Password2024!") is True
    assert has_year("Password2024!") is True
    assert strength == "Weak"
    assert score == 2
    assert "Avoid common words, passwords, or keyboard sequences." in tips
    assert "Avoid years like '2024' or '2004'." in tips


def test_keyboard_sequence_lowers_long_password():
    assert has_common_word("Asdfg!Strong1") is True
    score, strength, _, tips = evaluate_password("Asdfg!Strong1")
    assert strength == "Medium"
    assert score == 4
    assert "Avoid common words, passwords, or keyboard sequences." in tips


def test_repeated_chars_detected():
    assert has_repeated_chars("Aaaa!Strong12") is True
    score, strength, _, tips = evaluate_password("Aaaa!Strong12")
    assert strength == "Medium"
    assert score == 4
    assert "Avoid repeated characters like 'aaa' or '111'." in tips


def test_year_pattern_detected():
    assert has_year("MyStr0ng!2004") is True
    assert has_year("MyStr0ng!Pass") is False
    score, strength, _, _ = evaluate_password("MyStr0ng!2004")
    assert strength == "Medium"
    assert score == 4
