from __future__ import annotations

import pygame

from screens.base_screen import BaseScreen
from ui.button import Button
from ui.panel import Panel
from utils import colors
from utils.constants import SCREEN_MENU, WINDOW_HEIGHT, WINDOW_WIDTH
from utils.helpers import draw_vertical_gradient, format_difficulty_label, format_timestamp


class HistoryScreen(BaseScreen):
    """Scrollable view that shows saved game session results."""

    def __init__(self, manager) -> None:
        """Initialize list layout, fonts, and navigation button."""
        super().__init__(manager)

        self.title_font = pygame.font.SysFont("comicsansms", 66, bold=True)
        self.row_title_font = pygame.font.SysFont("comicsansms", 24, bold=True)
        self.row_body_font = pygame.font.SysFont("comicsansms", 21, bold=True)

        self.back_button = Button(
            pygame.Rect(24, 20, 120, 54),
            "Back",
            colors.BUTTON_PRIMARY,
            font_size=28,
            on_click=self._go_back,
        )

        self.list_panel = Panel(pygame.Rect(48, 108, WINDOW_WIDTH - 96, WINDOW_HEIGHT - 150))
        self.list_rect = pygame.Rect(68, 172, WINDOW_WIDTH - 136, WINDOW_HEIGHT - 238)

        self.records: list[dict] = []
        self.scroll_offset = 0
        self.row_height = 86

        self.history_repository = self.manager.app.history_repository

    def on_enter(self, **kwargs) -> None:
        """Load history data each time this screen is opened."""
        loaded = self.history_repository.load_history()
        self.records = list(reversed(loaded))
        self.scroll_offset = 0

    def _go_back(self) -> None:
        """Return to the main menu screen."""
        self.manager.switch_to(SCREEN_MENU)

    def handle_event(self, event) -> None:
        """Handle navigation and scrolling input."""
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self._go_back()

        self.back_button.handle_event(event)

        if event.type == pygame.MOUSEWHEEL:
            self.scroll_offset -= event.y * 34
            self._clamp_scroll()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 4:
                self.scroll_offset -= 34
                self._clamp_scroll()
            if event.button == 5:
                self.scroll_offset += 34
                self._clamp_scroll()

    def _clamp_scroll(self) -> None:
        """Keep scroll offset within valid list boundaries."""
        visible_height = self.list_rect.height
        content_height = len(self.records) * self.row_height
        max_offset = max(0, content_height - visible_height)
        self.scroll_offset = max(0, min(self.scroll_offset, max_offset))

    def draw(self, surface) -> None:
        """Render history title, controls, and list content."""
        draw_vertical_gradient(surface, colors.SKY_TOP, colors.SKY_BOTTOM)
        self.list_panel.draw(surface)

        title_surface = self.title_font.render("History", True, colors.TEXT_PRIMARY)
        title_rect = title_surface.get_rect(center=(WINDOW_WIDTH // 2, 92))
        surface.blit(title_surface, title_rect)

        self.back_button.draw(surface)

        if not self.records:
            empty_font = pygame.font.SysFont("comicsansms", 34, bold=True)
            empty_surface = empty_font.render("No game sessions yet.", True, colors.TEXT_MUTED)
            empty_rect = empty_surface.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            surface.blit(empty_surface, empty_rect)
            return

        self._draw_records(surface)

    def _draw_records(self, surface) -> None:
        """Render only visible history rows based on current scroll offset."""
        clip_rect = self.list_rect.copy()
        # Clip drawing to the list area so rows do not overlap panel borders.
        surface.set_clip(clip_rect)

        y_start = self.list_rect.y + 8 - self.scroll_offset

        for index, record in enumerate(self.records):
            row_top = y_start + index * self.row_height
            row_rect = pygame.Rect(self.list_rect.x, row_top, self.list_rect.width, self.row_height - 10)

            # Skip rows outside the viewport to keep drawing efficient.
            if row_rect.bottom < self.list_rect.y or row_rect.top > self.list_rect.bottom:
                continue

            background = (242, 247, 255) if index % 2 == 0 else (255, 255, 255)
            pygame.draw.rect(surface, background, row_rect, border_radius=14)
            pygame.draw.rect(surface, (201, 213, 245), row_rect, width=2, border_radius=14)

            played_at = format_timestamp(record.get("played_at", "Unknown"))
            difficulty = format_difficulty_label(record.get("difficulty", "unknown"))
            title = f"{played_at}  |  {difficulty}"

            stats = (
                f"Correct: {record.get('correct_count', 0)}   "
                f"Wrong: {record.get('wrong_count', 0)}   "
                f"Rounds: {record.get('rounds_played', 0)}   "
                f"Lives Left: {record.get('lives_left', 0)}"
            )

            completed = record.get("completed_all_rounds", False)
            footer = "Completed all 10 rounds" if completed else "Game ended before round 10"

            surface.blit(self.row_title_font.render(title, True, colors.TEXT_PRIMARY), (row_rect.x + 14, row_rect.y + 10))
            surface.blit(self.row_body_font.render(stats, True, colors.TEXT_PRIMARY), (row_rect.x + 14, row_rect.y + 38))
            surface.blit(self.row_body_font.render(footer, True, colors.TEXT_MUTED), (row_rect.x + 14, row_rect.y + 60))

        surface.set_clip(None)
