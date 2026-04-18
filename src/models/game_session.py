from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from utils.constants import STARTING_LIVES, TOTAL_ROUNDS


@dataclass
class GameSession:
    """Track progress and outcomes for a single game session."""

    difficulty: str
    total_rounds: int = TOTAL_ROUNDS
    lives: int = STARTING_LIVES
    current_round: int = 0
    correct_count: int = 0
    wrong_count: int = 0
    words: list[str] = field(default_factory=list)

    @property
    def rounds_played(self) -> int:
        """Return the number of rounds already resolved."""
        return self.current_round

    def mark_correct(self) -> None:
        """Record a correct answer and advance to the next round."""
        self.correct_count += 1
        self.current_round += 1

    def mark_wrong(self) -> None:
        """Record a wrong answer, lose one life, and advance rounds."""
        self.wrong_count += 1
        self.lives -= 1
        self.current_round += 1

    def is_finished(self) -> bool:
        """Return True when lives are depleted or all rounds were played."""
        return self.lives <= 0 or self.current_round >= self.total_rounds

    def to_history_record(self) -> dict:
        """Convert session state into a history entry payload."""
        return {
            "played_at": datetime.now().isoformat(timespec="seconds"),
            "difficulty": self.difficulty,
            "correct_count": self.correct_count,
            "wrong_count": self.wrong_count,
            "rounds_played": self.rounds_played,
            "lives_left": max(0, self.lives),
            "completed_all_rounds": self.current_round >= self.total_rounds,
        }
