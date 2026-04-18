from __future__ import annotations

import pygame

from screen_manager import ScreenManager
from screens.difficulty_screen import DifficultyScreen
from screens.game_screen import GameScreen
from screens.history_screen import HistoryScreen
from screens.menu_screen import MenuScreen
from services.history_repository import HistoryRepository
from services.word_repository import WordRepository
from utils.constants import (
    APP_TITLE,
    FPS,
    SCREEN_DIFFICULTY,
    SCREEN_GAME,
    SCREEN_HISTORY,
    SCREEN_MENU,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)


class GameApp:
    """Own the game window, shared services, and main loop."""

    def __init__(self) -> None:
        """Initialize Pygame, repositories, and all screens."""
        pygame.init()
        pygame.display.set_caption(APP_TITLE)

        self.window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.is_running = True

        self.word_repository = WordRepository()
        self.history_repository = HistoryRepository()

        self.screen_manager = ScreenManager(self)
        self._register_screens()

    def _register_screens(self) -> None:
        """Register every app screen with the screen manager."""
        self.screen_manager.register(SCREEN_MENU, MenuScreen(self.screen_manager))
        self.screen_manager.register(SCREEN_DIFFICULTY, DifficultyScreen(self.screen_manager))
        self.screen_manager.register(SCREEN_GAME, GameScreen(self.screen_manager))
        self.screen_manager.register(SCREEN_HISTORY, HistoryScreen(self.screen_manager))

    def run(self) -> None:
        """Start the app loop and keep updating until stopped."""
        self.screen_manager.switch_to(SCREEN_MENU)

        while self.is_running:
            delta_time = self.clock.tick(FPS) / 1000.0

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.stop()
                else:
                    self.screen_manager.handle_event(event)

            self.screen_manager.update(delta_time)
            self.screen_manager.draw(self.window)
            pygame.display.flip()

        pygame.quit()

    def stop(self) -> None:
        """Request the main loop to stop on the next frame."""
        self.is_running = False
