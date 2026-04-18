from __future__ import annotations

import pygame

from utils import colors


class Panel:
    """Rounded panel container used as a background for screen sections."""

    def __init__(self, rect: pygame.Rect) -> None:
        """Create a panel with the given rectangle bounds."""
        self.rect = rect

    def draw(self, surface, title: str = "", title_font=None) -> None:
        """Draw the panel and an optional title at the top."""
        pygame.draw.rect(surface, (29, 35, 62), self.rect.move(0, 4), border_radius=24)
        pygame.draw.rect(surface, colors.PANEL_BACKGROUND, self.rect, border_radius=24)
        pygame.draw.rect(surface, colors.PANEL_BORDER, self.rect, width=3, border_radius=24)

        if title and title_font is not None:
            title_surface = title_font.render(title, True, colors.TEXT_PRIMARY)
            title_rect = title_surface.get_rect(midtop=(self.rect.centerx, self.rect.y + 18))
            surface.blit(title_surface, title_rect)
