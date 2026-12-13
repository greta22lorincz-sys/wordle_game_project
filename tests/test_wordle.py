import random
import pytest
from dictionary import choose_secret
from domain import GameState, GameStatus, LetterMark
from wordle import evaluate_guess, transition, compatible_candidates, normalize_word

def test_correct_guess_is_all_green():
    assert all(m is LetterMark.CORRECT for m in evaluate_guess("carte", "carte"))

def test_no_common_letters_are_absent():
    assert all(m is LetterMark.ABSENT for m in evaluate_guess("xxxxx", "carte"))

def test_misplaced_letter_is_present():
    assert evaluate_guess("txxxx", "carte")[0] is LetterMark.PRESENT

def test_duplicate_letters_not_overcounted():
    marks = evaluate_guess("aaaaa", "carte")
    assert sum(m is not LetterMark.ABSENT for m in marks) == 1

def test_old_state_is_unchanged():
    old = GameState()
    new, _ = transition(old, "carte", "carte")
    assert old.attempts == ()
    assert new.status is GameStatus.WON

def test_secret_remains_a_candidate():
    words = ("carte", "câine", "pâine", "soare")
    state, _ = transition(GameState(), "câine", "carte")
    assert "carte" in tuple(compatible_candidates(words, state.attempts))

def test_injected_randomness_is_reproducible():
    words = ("carte", "câine", "pâine")
    assert choose_secret(words, random.Random(12)) == choose_secret(words, random.Random(12))

def test_diacritic_normalization():
    assert normalize_word("CÂINE") == normalize_word("câine")

def test_invalid_word_rejected():
    with pytest.raises(ValueError):
        transition(GameState(), "abc", "carte")

def test_cannot_play_after_win():
    state, _ = transition(GameState(), "carte", "carte")
    with pytest.raises(ValueError):
        transition(state, "pâine", "carte")
