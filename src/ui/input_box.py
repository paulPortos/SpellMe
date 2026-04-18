from __future__ import annotations

import pygame

from utils import colors
from utils.constants import MAX_TYPED_CHARS


class InputBox:
    """Text input widget with keyboard handling and blinking cursor."""

    def __init__(
        self,
        rect: pygame.Rect,
        placeholder: str = "Type your answer",
        font_size: int = 40,
        on_submit=None,
    ) -> None:
        """Create an input box with optional submit callback."""
        self.rect = rect
        self.placeholder = placeholder
        self.on_submit = on_submit

        self.text = ""
        self.active = True

        self.font = pygame.font.SysFont("comicsansms", font_size, bold=True)
        self.placeholder_font = pygame.font.SysFont("comicsansms", max(22, font_size - 12))

        self._blink_timer = 0.0
        self._show_cursor = True

    def clear(self) -> None:
        """Reset the current input text to empty."""
        self.text = ""

    def set_active(self, is_active: bool) -> None:
        """Enable or disable typing focus for this input box."""
        self.active = is_active

    def update(self, delta_time: float) -> None:
        """Advance cursor blink timing."""
        self._blink_timer += delta_time
        if self._blink_timer >= 0.5:
            self._blink_timer = 0.0
            self._show_cursor = not self._show_cursor

    def handle_event(self, event) -> None:
        """Handle mouse focus and keyboard text input."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self.active = self.rect.collidepoint(event.pos)

        if event.type != pygame.KEYDOWN or not self.active:
            return

        if event.key == pygame.K_RETURN:
            if self.on_submit is not None:
                self.on_submit()
            return

        if event.key == pygame.K_BACKSPACE:
            self.text = self.text[:-1]
            return

        if len(self.text) >= MAX_TYPED_CHARS:
            return

        character = event.unicode
        if character.isalpha():
            self.text += character

    def draw(self, surface) -> None:
        """Render the input box, text, and blinking cursor."""
        border_color = colors.INPUT_ACTIVE_BORDER if self.active else colors.INPUT_BORDER
        pygame.draw.rect(surface, colors.INPUT_BACKGROUND, self.rect, border_radius=18)
        pygame.draw.rect(surface, border_color, self.rect, width=3, border_radius=18)

        if self.text:
            text_surface = self.font.render(self.text, True, colors.TEXT_PRIMARY)
            surface.blit(text_surface, (self.rect.x + 16, self.rect.y + 12))

            if self.active and self._show_cursor:
                # Cursor position tracks the rendered text width for natural typing.
                cursor_x = self.rect.x + 18 + text_surface.get_width()
                cursor_top = self.rect.y + 12
                cursor_bottom = self.rect.y + self.rect.height - 12
                pygame.draw.line(
                    surface,
                    colors.TEXT_PRIMARY,
                    (cursor_x, cursor_top),
                    (cursor_x, cursor_bottom),
                    2,
                )
        else:
            placeholder_surface = self.placeholder_font.render(
                self.placeholder,
                True,
                colors.TEXT_MUTED,
            )
            surface.blit(placeholder_surface, (self.rect.x + 16, self.rect.y + 18))
