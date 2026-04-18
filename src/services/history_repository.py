from __future__ import annotations

import json

from settings import history_file_path


class HistoryRepository:
    """Persist and retrieve completed game results from local JSON storage."""

    def __init__(self) -> None:
        """Point to the history file and ensure it exists."""
        self.file_path = history_file_path()
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Create an empty history file when missing."""
        if self.file_path.exists():
            return

        self.file_path.write_text("[]", encoding="utf-8")

    def load_history(self) -> list[dict]:
        """Load all valid history entries from disk."""
        self._ensure_file_exists()
        try:
            data = json.loads(self.file_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return []

        if not isinstance(data, list):
            return []

        return [item for item in data if isinstance(item, dict)]

    def add_result(self, result: dict) -> None:
        """Append one session result and write the updated history file."""
        history = self.load_history()
        history.append(result)
        self.file_path.write_text(
            json.dumps(history, indent=2),
            encoding="utf-8",
        )
