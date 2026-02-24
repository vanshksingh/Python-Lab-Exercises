from collections import Counter
from pathlib import Path


def count_words(path: str | Path) -> Counter:
    """Count lowercase word frequencies in a text file."""
    text = Path(path).read_text(encoding='utf-8').lower()
    return Counter(text.split())
