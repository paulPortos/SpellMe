from __future__ import annotations

import random
from datetime import datetime

import pygame


def draw_vertical_gradient(surface, top_color, bottom_color) -> None:
    """Fill a surface with a top-to-bottom color gradient."""
    width, height = surface.get_size()
    if height <= 1:
        surface.fill(top_color)
        return

    for y in range(height):
        # Blend each channel based on row position to produce a smooth gradient.
        blend = y / (height - 1)
        color = (
            int(top_color[0] + (bottom_color[0] - top_color[0]) * blend),
            int(top_color[1] + (bottom_color[1] - top_color[1]) * blend),
            int(top_color[2] + (bottom_color[2] - top_color[2]) * blend),
        )
        pygame.draw.line(surface, color, (0, y), (width, y))


def scramble_word(word: str) -> str:
    """Return a shuffled version of the word, if one can be produced."""
    letters = list(word)
    if len(letters) <= 1:
        return word

    for _ in range(12):
        # Retry a few times to avoid returning the exact same sequence.
        random.shuffle(letters)
        scrambled = "".join(letters)
        if scrambled.lower() != word.lower():
            return scrambled

    return word


def format_difficulty_label(difficulty: str) -> str:
    """Convert a difficulty key into a display-friendly label."""
    return difficulty.capitalize()


def format_timestamp(timestamp: str) -> str:
    """Format an ISO timestamp for history display, with fallback safety."""
    try:
        parsed = datetime.fromisoformat(timestamp)
        return parsed.strftime("%b %d, %Y %I:%M %p")
    except (TypeError, ValueError):
        return timestamp
