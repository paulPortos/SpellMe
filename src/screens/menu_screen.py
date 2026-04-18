from __future__ import annotations

import math

import pygame

from screens.base_screen import BaseScreen
from ui.button import Button
from utils import colors
from utils.constants import SCREEN_DIFFICULTY, SCREEN_HISTORY, WINDOW_HEIGHT, WINDOW_WIDTH
from utils.helpers import draw_vertical_gradient


class MenuScreen(BaseScreen):
    """Main menu screen with play and history actions."""

    def __init__(self, manager) -> None:
        """Build menu UI controls and title fonts."""
        super().__init__(manager)

        center_x = WINDOW_WIDTH // 2
        self.play_button = Button(
            pygame.Rect(center_x - 170, 280, 340, 96),
            "Play",
            colors.BUTTON_PLAY,
            font_size=48,
            on_click=self._go_to_difficulty,
        )
        self.history_button = Button(
            pygame.Rect(center_x - 140, 400, 280, 78),
            "History",
            colors.BUTTON_HISTORY,
            font_size=38,
            on_click=self._go_to_history,
        )

        self.title_font = pygame.font.SysFont("comicsansms", 92, bold=True)
        self.subtitle_font = pygame.font.SysFont("comicsansms", 30, bold=True)

        self._time = 0.0

    def _go_to_difficulty(self) -> None:
        """Navigate to the difficulty selection screen."""
        self.manager.switch_to(SCREEN_DIFFICULTY)

    def _go_to_history(self) -> None:
        """Navigate to the history screen."""
        self.manager.switch_to(SCREEN_HISTORY)

    def handle_event(self, event) -> None:
        """Handle keyboard shortcuts and button interactions."""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                self._go_to_difficulty()
            if event.key == pygame.K_h:
                self._go_to_history()

        self.play_button.handle_event(event)
        self.history_button.handle_event(event)

    def update(self, delta_time: float) -> None:
        """Advance animation timer used for subtle menu motion."""
        self._time += delta_time

    def draw(self, surface) -> None:
        """Render the full menu scene."""
        draw_vertical_gradient(surface, colors.SKY_TOP, colors.SKY_BOTTOM)
        self._draw_decorations(surface)

        title_y = 110 + int(math.sin(self._time * 2.3) * 7)
        title_surface = self.title_font.render("SpellMe", True, colors.TEXT_PRIMARY)
        title_rect = title_surface.get_rect(center=(WINDOW_WIDTH // 2, title_y))
        surface.blit(title_surface, title_rect)

        subtitle = self.subtitle_font.render("A fun spelling game for kids", True, colors.TEXT_MUTED)
        subtitle_rect = subtitle.get_rect(center=(WINDOW_WIDTH // 2, 190))
        surface.blit(subtitle, subtitle_rect)

        self.play_button.draw(surface)
        self.history_button.draw(surface)

    def _draw_decorations(self, surface) -> None:
        """Draw floating bubbles that add playful visual movement."""
        bubble_positions = [
            (120, 120, 38, (255, 215, 122)),
            (830, 130, 44, (255, 154, 133)),
            (95, 500, 46, (148, 224, 167)),
            (845, 520, 34, (160, 187, 255)),
        ]

        for x, y, radius, color in bubble_positions:
            # Use sine-based offsets so bubbles drift gently up and down.
            offset_y = int(math.sin(self._time * 1.8 + x * 0.01) * 4)
            pygame.draw.circle(surface, color, (x, y + offset_y), radius)
            pygame.draw.circle(surface, (255, 255, 255), (x - 10, y - 10 + offset_y), 10)
