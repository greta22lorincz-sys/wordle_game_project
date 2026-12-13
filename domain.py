from dataclasses import dataclass
from enum import Enum
from typing import Tuple

class LetterMark(Enum):
    CORRECT = "corect"
    PRESENT = "prezent"
    ABSENT = "absent"

class GameStatus(Enum):
    PLAYING = "în desfășurare"
    WON = "câștigat"
    LOST = "pierdut"

@dataclass(frozen=True)
class Attempt:
    word: str
    marks: Tuple[LetterMark, ...]

@dataclass(frozen=True)
class GameState:
    attempts: Tuple[Attempt, ...] = ()
    max_attempts: int = 6
    status: GameStatus = GameStatus.PLAYING

    @property
    def attempts_left(self) -> int:
        return self.max_attempts - len(self.attempts)
