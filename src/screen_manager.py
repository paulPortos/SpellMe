from __future__ import annotations

from typing import Dict, Optional


class ScreenManager:
    """Register, switch, and delegate events to active screens."""

    def __init__(self, app) -> None:
        """Initialize the manager with an app reference and empty screen map."""
        self.app = app
        self._screens: Dict[str, object] = {}
        self.current_screen: Optional[object] = None

    def register(self, name: str, screen: object) -> None:
        """Register a screen instance under a lookup name."""
        self._screens[name] = screen

    def switch_to(self, name: str, **kwargs) -> None:
        """Exit the current screen and enter another one by name."""
        if name not in self._screens:
            raise ValueError(f"Unknown screen: {name}")

        if self.current_screen is not None:
            self.current_screen.on_exit()

        self.current_screen = self._screens[name]
        self.current_screen.on_enter(**kwargs)

    def handle_event(self, event) -> None:
        """Forward a Pygame event to the active screen."""
        if self.current_screen is not None:
            self.current_screen.handle_event(event)

    def update(self, delta_time: float) -> None:
        """Update the active screen with elapsed time in seconds."""
        if self.current_screen is not None:
            self.current_screen.update(delta_time)

    def draw(self, surface) -> None:
        """Ask the active screen to render onto the provided surface."""
        if self.current_screen is not None:
            self.current_screen.draw(surface)
