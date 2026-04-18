from __future__ import annotations

import pygame

from screens.base_screen import BaseScreen
from ui.button import Button
from utils import colors
from utils.constants import SCREEN_GAME, SCREEN_MENU, WINDOW_HEIGHT, WINDOW_WIDTH
from utils.helpers import draw_vertical_gradient


class DifficultyScreen(BaseScreen):
    """Difficulty selection screen for starting a new session."""

    def __init__(self, manager) -> None:
        """Create difficulty and navigation buttons."""
        super().__init__(manager)

        center_x = WINDOW_WIDTH // 2
        self.easy_button = Button(
            pygame.Rect(center_x - 180, 170, 360, 88),
            "Easy",
            (92, 210, 125),
            font_size=42,
            on_click=lambda: self._start_game("easy"),
        )
        self.medium_button = Button(
            pygame.Rect(center_x - 180, 290, 360, 88),
            "Medium",
            (255, 184, 88),
            font_size=42,
            on_click=lambda: self._start_game("medium"),
        )
        self.hard_button = Button(
            pygame.Rect(center_x - 180, 410, 360, 88),
            "Hard",
            (255, 126, 108),
            font_size=42,
            on_click=lambda: self._start_game("hard"),
        )
        self.back_button = Button(
            pygame.Rect(24, 20, 120, 54),
            "Back",
            colors.BUTTON_PRIMARY,
            font_size=28,
            on_click=self._go_back,
        )

        self.title_font = pygame.font.SysFont("comicsansms", 72, bold=True)
        self.info_font = pygame.font.SysFont("comicsansms", 26, bold=True)

    def _start_game(self, difficulty: str) -> None:
        """Open the game screen with the selected difficulty."""
        self.manager.switch_to(SCREEN_GAME, difficulty=difficulty)

    def _go_back(self) -> None:
        """Return to the main menu."""
        self.manager.switch_to(SCREEN_MENU)

    def handle_event(self, event) -> None:
        """Handle keyboard back action and button clicks."""
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self._go_back()

        self.easy_button.handle_event(event)
        self.medium_button.handle_event(event)
        self.hard_button.handle_event(event)
        self.back_button.handle_event(event)

    def draw(self, surface) -> None:
        """Render the difficulty options and helper text."""
        draw_vertical_gradient(surface, colors.SKY_TOP, colors.SKY_BOTTOM)

        title_surface = self.title_font.render("Choose Difficulty", True, colors.TEXT_PRIMARY)
        title_rect = title_surface.get_rect(center=(WINDOW_WIDTH // 2, 86))
        surface.blit(title_surface, title_rect)

        self.easy_button.draw(surface)
        self.medium_button.draw(surface)
        self.hard_button.draw(surface)
        self.back_button.draw(surface)

        self._draw_descriptions(surface)

    def _draw_descriptions(self, surface) -> None:
        """Draw short explanations under each difficulty button."""
        descriptions = [
            ("Easy: short common words", 266),
            ("Medium: moderate words", 386),
            ("Hard: longer words", 506),
        ]

        for text, y in descriptions:
            text_surface = self.info_font.render(text, True, colors.TEXT_MUTED)
            text_rect = text_surface.get_rect(center=(WINDOW_WIDTH // 2, y))
            surface.blit(text_surface, text_rect)
