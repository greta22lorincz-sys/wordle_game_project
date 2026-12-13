from pathlib import Path
import random

from dictionary import load_dictionary, choose_secret
from domain import GameState, GameStatus, LetterMark
from wordle import normalize_word, validate_word, transition, compatible_candidates

BASE_DIR = Path(__file__).resolve().parent
DICTIONARY_PATH = BASE_DIR / "data" / "cuvinte.txt"

def show_marks(marks):
    symbols = {
        LetterMark.CORRECT: "🟩",
        LetterMark.PRESENT: "🟨",
        LetterMark.ABSENT: "⬜",
    }
    print(" ".join(symbols[m] for m in marks))

def main():
    words = load_dictionary(DICTIONARY_PATH)
    secret = choose_secret(words, random.Random())
    state = GameState(max_attempts=6)

    print("\nWORDLE ÎN LIMBA ROMÂNĂ")
    print("Ghicește cuvântul secret de 5 litere. Ai 6 încercări.")
    print("🟩 corect | 🟨 prezent în altă poziție | ⬜ absent")
    print("Diacriticele contează: s și ș sunt litere diferite.\n")

    while state.status is GameStatus.PLAYING:
        guess = normalize_word(input(
            f"Încercarea {len(state.attempts) + 1}/6: "
        ))
        if not validate_word(guess):
            print("Introdu un cuvânt de exact 5 litere.")
            continue
        if guess not in words:
            print("Cuvântul nu este în dicționar.")
            continue

        state, marks = transition(state, guess, secret)
        show_marks(marks)

        suggestion = next(compatible_candidates(words, state.attempts), None)
        if suggestion and state.status is GameStatus.PLAYING:
            print("Sugestia asistentului:", suggestion)
        print("Încercări rămase:", state.attempts_left, "\n")

    if state.status is GameStatus.WON:
        print("Felicitări! Ai ghicit cuvântul!")
    else:
        print("Joc terminat. Cuvântul era:", secret)

if __name__ == "__main__":
    main()
