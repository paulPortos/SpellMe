from __future__ import annotations

import json
import random

from settings import data_file_path


class WordRepository:
    """Load, clean, and provide words grouped by difficulty."""

    FILE_NAMES = {
        "easy": "words_easy.json",
        "medium": "words_medium.json",
        "hard": "words_hard.json",
    }

    def __init__(self) -> None:
        """Load all configured word lists into memory."""
        self.words_by_difficulty: dict[str, list[str]] = {}
        for difficulty, file_name in self.FILE_NAMES.items():
            self.words_by_difficulty[difficulty] = self._load_words(file_name)

    def _load_words(self, file_name: str) -> list[str]:
        """Read and sanitize words from one JSON file."""
        file_path = data_file_path(file_name)
        if not file_path.exists():
            return []

        try:
            data = json.loads(file_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return []

        if not isinstance(data, list):
            return []

        cleaned_words: list[str] = []
        seen: set[str] = set()

        for item in data:
            if not isinstance(item, str):
                continue

            # Keep only alphabetic, lowercase, unique words.
            word = item.strip().lower()
            if not word.isalpha() or word in seen:
                continue

            cleaned_words.append(word)
            seen.add(word)

        return cleaned_words

    def get_words_for_game(self, difficulty: str, count: int) -> list[str]:
        """Return a list of words for one session, sampling with replacement if needed."""
        words = self.words_by_difficulty.get(difficulty, [])
        if not words:
            return []

        if len(words) >= count:
            return random.sample(words, count)

        return [random.choice(words) for _ in range(count)]
