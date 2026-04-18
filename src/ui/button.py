from __future__ import annotations

import pygame

from utils import colors


def _adjust_color(color, amount: int):
    """Lighten or darken an RGB color by a signed amount."""
    return tuple(max(0, min(255, channel + amount)) for channel in color)


class Button:
    """Clickable rounded button with hover and press visuals."""

    def __init__(
        self,
        rect: pygame.Rect,
        text: str,
        bg_color,
        text_color=colors.TEXT_PRIMARY,
        font_size: int = 38,
        on_click=None,
    ) -> None:
        """Create a button with geometry, style, and click callback."""
        self.rect = rect
        self.text = text
        self.bg_color = bg_color
        self.text_color = text_color
        self.on_click = on_click

        self.is_hovered = False
        self.is_pressed = False

        self.font = pygame.font.SysFont("comicsansms", font_size, bold=True)

    def handle_event(self, event) -> None:
        """Update hover/press state and run callback on click release."""
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.is_pressed = True

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            should_fire = self.is_pressed and self.rect.collidepoint(event.pos)
            self.is_pressed = False
            if should_fire and self.on_click is not None:
                self.on_click()

    def draw(self, surface) -> None:
        """Render the button with depth, hover tint, and centered label."""
        draw_rect = self.rect.copy()
        if self.is_pressed:
            draw_rect.y += 3

        # Draw a shadow first to create a simple raised button effect.
        shadow_rect = draw_rect.copy()
        shadow_rect.y += 4
        pygame.draw.rect(surface, (39, 53, 94), shadow_rect, border_radius=22)

        fill_color = self.bg_color
        if self.is_hovered:
            fill_color = _adjust_color(fill_color, colors.BUTTON_HOVER_SHIFT)

        pygame.draw.rect(surface, fill_color, draw_rect, border_radius=22)
        pygame.draw.rect(surface, (255, 255, 255), draw_rect, width=3, border_radius=22)

        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=draw_rect.center)
        surface.blit(text_surface, text_rect)
