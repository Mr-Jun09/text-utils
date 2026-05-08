def reverse(text: str) -> str:
    return text[::-1]


def count_words(text: str) -> int:
    if not text.strip():
        return 0
    return len(text.split())


def is_palindrome(text: str) -> bool:
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def truncate(text: str, max_length: int) -> str:
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."
