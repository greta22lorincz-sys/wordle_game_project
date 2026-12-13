import unicodedata
from typing import Iterable, Iterator, Sequence, Tuple
from domain import Attempt, GameState, GameStatus, LetterMark

WORD_LENGTH = 5

def normalize_word(word: str) -> str:
    # Preserve Romanian diacritics; NFC makes composed forms consistent.
    return unicodedata.normalize("NFC", word.strip().casefold())

def validate_word(word: str) -> bool:
    word = normalize_word(word)
    return len(word) == WORD_LENGTH and word.isalpha()

def evaluate_guess(guess: str, secret: str) -> Tuple[LetterMark, ...]:
    guess, secret = normalize_word(guess), normalize_word(secret)
    if not validate_word(guess) or not validate_word(secret):
        raise ValueError("Both words must contain exactly five letters.")

    result = [LetterMark.ABSENT] * WORD_LENGTH
    remaining = list(secret)

    # First pass: exact matches.
    for i, letter in enumerate(guess):
        if letter == secret[i]:
            result[i] = LetterMark.CORRECT
            remaining[i] = None

    # Second pass: misplaced letters, without counting duplicates twice.
    for i, letter in enumerate(guess):
        if result[i] is LetterMark.CORRECT:
            continue
        if letter in remaining:
            result[i] = LetterMark.PRESENT
            remaining[remaining.index(letter)] = None

    return tuple(result)

def transition(state: GameState, guess: str, secret: str):
    """Pure reducer: returns (new_state, marks), without mutating state."""
    guess, secret = normalize_word(guess), normalize_word(secret)
    if state.status is not GameStatus.PLAYING:
        raise ValueError("The game has already ended.")
    if not validate_word(guess) or not validate_word(secret):
        raise ValueError("Words must contain exactly five letters.")
    if state.attempts_left <= 0:
        raise ValueError("No attempts remain.")

    marks = evaluate_guess(guess, secret)
    attempts = state.attempts + (Attempt(guess, marks),)

    if all(mark is LetterMark.CORRECT for mark in marks):
        status = GameStatus.WON
    elif len(attempts) >= state.max_attempts:
        status = GameStatus.LOST
    else:
        status = GameStatus.PLAYING

    return GameState(attempts, state.max_attempts, status), marks

def compatible_candidates(words: Iterable[str],
                          history: Sequence[Attempt]) -> Iterator[str]:
    """Lazily yield words matching every feedback pattern in history."""
    for raw in words:
        candidate = normalize_word(raw)
        if not validate_word(candidate):
            continue
        if all(evaluate_guess(a.word, candidate) == a.marks for a in history):
            yield candidate
