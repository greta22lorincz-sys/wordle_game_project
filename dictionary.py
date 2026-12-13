from pathlib import Path
from typing import Iterable
from wordle import normalize_word, validate_word

def load_dictionary(path: str | Path) -> tuple[str, ...]:
    words = []
    seen = set()
    with open(path, encoding="utf-8") as file:
        for line in file:
            word = normalize_word(line)
            if validate_word(word) and word not in seen:
                words.append(word)
                seen.add(word)
    if not words:
        raise ValueError("Dictionary contains no valid five-letter words.")
    return tuple(words)

def choose_secret(words: Iterable[str], rng) -> str:
    """Randomness is injected through an object providing choice()."""
    choices = tuple(words)
    if not choices:
        raise ValueError("Cannot choose from an empty dictionary.")
    return rng.choice(choices)
