from text_utils import reverse, count_words, is_palindrome, truncate


def test_reverse_basic():
    assert reverse("hello") == "olleh"


def test_reverse_empty():
    assert reverse("") == ""


def test_count_words_basic():
    assert count_words("hello world") == 2


def test_count_words_empty():
    assert count_words("") == 0


def test_count_words_whitespace():
    assert count_words("   ") == 0


def test_is_palindrome_true():
    assert is_palindrome("racecar") is True


def test_is_palindrome_false():
    assert is_palindrome("hello") is False


def test_is_palindrome_with_spaces():
    assert is_palindrome("a man a plan a canal panama") is True


def test_truncate_short_text():
    assert truncate("hi", 10) == "hi"


def test_truncate_exact_length():
    assert truncate("hello", 5) == "hello"


def test_truncate_long_text():
    assert truncate("hello world", 5) == "hello..."
