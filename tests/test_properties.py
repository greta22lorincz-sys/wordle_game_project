from hypothesis import given, strategies as st
from domain import GameState, GameStatus, LetterMark
from wordle import evaluate_guess, transition, compatible_candidates

WORDS = ["carte", "câine", "pâine", "lapte", "soare",
         "verde", "munte", "noroc", "copil", "lucru"]

@given(st.sampled_from(WORDS))
def test_secret_guess_is_all_correct(secret):
    assert all(m is LetterMark.CORRECT for m in evaluate_guess(secret, secret))

@given(st.sampled_from(WORDS))
def test_secret_stays_among_candidates(secret):
    state, _ = transition(GameState(), "carte", secret)
    assert secret in tuple(compatible_candidates(WORDS, state.attempts))

@given(st.sampled_from(WORDS))
def test_exact_guess_wins(secret):
    state, _ = transition(GameState(), secret, secret)
    assert state.status is GameStatus.WON

@given(st.sampled_from(WORDS))
def test_transition_does_not_mutate_previous_state(secret):
    old = GameState()
    transition(old, secret, "carte")
    assert old.attempts == ()
    assert old.status is GameStatus.PLAYING
