def is_palindrome(text: str) -> bool:
    """Case-insensitive alphanumeric palindrome check."""
    cleaned = ''.join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]
