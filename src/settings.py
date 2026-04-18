from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def bundle_root() -> Path:
    """Return the resource root for source and bundled runs."""
    if getattr(sys, "frozen", False):
        return Path(getattr(sys, "_MEIPASS", PROJECT_ROOT))
    return PROJECT_ROOT


def data_file_path(file_name: str) -> Path:
    """Read data files from bundle when available, then fallback to source data/."""
    bundled_file = bundle_root() / "data" / file_name
    if bundled_file.exists():
        return bundled_file
    return PROJECT_ROOT / "data" / file_name


def history_file_path() -> Path:
    """Store game history in a writable location for both source and bundled runs."""
    if getattr(sys, "frozen", False):
        if sys.platform.startswith("darwin"):
            base_dir = Path.home() / "Library" / "Application Support" / "SpellMe"
        elif sys.platform.startswith("win"):
            base_dir = Path.home() / "AppData" / "Roaming" / "SpellMe"
        else:
            base_dir = Path.home() / ".spellme"
    else:
        base_dir = PROJECT_ROOT / "data"

    base_dir.mkdir(parents=True, exist_ok=True)
    return base_dir / "history.json"
