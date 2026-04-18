from __future__ import annotations

import pygame

from models.game_session import GameSession
from screens.base_screen import BaseScreen
from ui.button import Button
from ui.input_box import InputBox
from ui.panel import Panel
from utils import colors
from utils.constants import (
    SCREEN_GAME,
    SCREEN_MENU,
    STARTING_LIVES,
    TOTAL_ROUNDS,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from utils.helpers import draw_vertical_gradient, format_difficulty_label, scramble_word


class GameScreen(BaseScreen):
    """Main gameplay screen for running one spelling session."""

    def __init__(self, manager) -> None:
        """Build gameplay UI and initialize per-session state fields."""
        super().__init__(manager)

        self.title_font = pygame.font.SysFont("comicsansms", 52, bold=True)
        self.word_font = pygame.font.SysFont("comicsansms", 72, bold=True)
        self.info_font = pygame.font.SysFont("comicsansms", 30, bold=True)
        self.small_font = pygame.font.SysFont("comicsansms", 24, bold=True)

        self.main_panel = Panel(pygame.Rect(34, 96, WINDOW_WIDTH - 68, WINDOW_HEIGHT - 130))

        self.input_box = InputBox(
            pygame.Rect(74, 352, 580, 74),
            placeholder="Type your answer",
            on_submit=self._submit_answer,
        )

        self.submit_button = Button(
            pygame.Rect(680, 352, 210, 74),
            "Submit",
            colors.BUTTON_PRIMARY,
            font_size=34,
            on_click=self._submit_answer,
        )
        self.hint_button = Button(
            pygame.Rect(420, 448, 180, 64),
            "Hint",
            colors.BUTTON_HINT,
            font_size=30,
            on_click=self._show_hint,
        )
        self.quit_button = Button(
            pygame.Rect(624, 448, 266, 64),
            "Quit To Menu",
            colors.BUTTON_DANGER,
            font_size=30,
            on_click=self._go_to_menu,
        )

        self.play_again_button = Button(
            pygame.Rect(286, 472, 180, 68),
            "Play Again",
            colors.BUTTON_PLAY,
            font_size=30,
            on_click=self._play_again,
        )
        self.end_menu_button = Button(
            pygame.Rect(498, 472, 180, 68),
            "Menu",
            colors.BUTTON_HISTORY,
            font_size=30,
            on_click=self._go_to_menu,
        )

        self.word_repository = self.manager.app.word_repository
        self.history_repository = self.manager.app.history_repository

        self.session: GameSession | None = None
        self.difficulty = "easy"
        self.current_word = ""
        self.scrambled_word = ""

        self.hint_used = False
        self.feedback_text = ""
        self.feedback_color = colors.TEXT_PRIMARY

        self.waiting_next_round = False
        self.next_round_at = 0

        self.game_over = False
        self.result_saved = False
        self.error_message = ""

    def on_enter(self, **kwargs) -> None:
        """Start a new session when this screen becomes active."""
        difficulty = kwargs.get("difficulty", "easy")
        self._start_session(difficulty)

    def _start_session(self, difficulty: str) -> None:
        """Reset state and load words for the chosen difficulty."""
        self.difficulty = difficulty
        self.session = GameSession(
            difficulty=difficulty,
            total_rounds=TOTAL_ROUNDS,
            lives=STARTING_LIVES,
        )

        self.session.words = self.word_repository.get_words_for_game(difficulty, TOTAL_ROUNDS)
        self.current_word = ""
        self.scrambled_word = ""

        self.hint_used = False
        self.feedback_text = ""
        self.feedback_color = colors.TEXT_PRIMARY

        self.waiting_next_round = False
        self.next_round_at = 0

        self.game_over = False
        self.result_saved = False
        self.error_message = ""

        self.input_box.clear()
        self.input_box.set_active(True)

        if not self.session.words:
            self.error_message = "No words found. Please check data files."
            self.game_over = True
            return

        self._prepare_round()

    def _prepare_round(self) -> None:
        """Load the current round word and reset round-level UI state."""
        if self.session is None or self.session.current_round >= len(self.session.words):
            return

        self.current_word = self.session.words[self.session.current_round]
        self.scrambled_word = scramble_word(self.current_word)

        self.hint_used = False
        self.feedback_text = ""
        self.feedback_color = colors.TEXT_PRIMARY

        self.waiting_next_round = False
        self.input_box.clear()
        self.input_box.set_active(True)

    def _submit_answer(self) -> None:
        """Validate typed input, update session stats, and advance flow."""
        if self.session is None or self.game_over or self.waiting_next_round:
            return

        answer = self.input_box.text.strip().lower()
        if not answer:
            self.feedback_text = "Type your answer first."
            self.feedback_color = colors.TEXT_PRIMARY
            return

        if answer == self.current_word.lower():
            self.session.mark_correct()
            self.feedback_text = "Correct! Nice work!"
            self.feedback_color = colors.CORRECT
        else:
            self.session.mark_wrong()
            self.feedback_text = f"Wrong. Correct spelling: {self.current_word.upper()}"
            self.feedback_color = colors.WRONG

        if self.session.is_finished():
            self._finish_session()
            return

        # Briefly delay the next round so feedback text is visible.
        self.waiting_next_round = True
        self.next_round_at = pygame.time.get_ticks() + 1200
        self.input_box.set_active(False)

    def _show_hint(self) -> None:
        """Reveal first letter and word length once per round."""
        if self.session is None or self.game_over or self.waiting_next_round:
            return

        if self.hint_used:
            self.feedback_text = "Hint already used this round."
            self.feedback_color = colors.TEXT_MUTED
            return

        first_letter = self.current_word[0].upper()
        length = len(self.current_word)
        self.feedback_text = f"Hint: starts with {first_letter} and has {length} letters."
        self.feedback_color = colors.TEXT_MUTED
        self.hint_used = True

    def _finish_session(self) -> None:
        """End the session, save history once, and show result feedback."""
        if self.session is None:
            return

        self.game_over = True
        self.waiting_next_round = False
        self.input_box.set_active(False)

        if not self.result_saved and not self.error_message:
            self.history_repository.add_result(self.session.to_history_record())
            self.result_saved = True

        if self.session.lives <= 0:
            self.feedback_text = "Game over! You ran out of lives."
            self.feedback_color = colors.WRONG
        else:
            self.feedback_text = "Great job! You finished all rounds."
            self.feedback_color = colors.CORRECT

    def _play_again(self) -> None:
        """Restart gameplay using the same difficulty."""
        self.manager.switch_to(SCREEN_GAME, difficulty=self.difficulty)

    def _go_to_menu(self) -> None:
        """Leave gameplay and return to the menu screen."""
        self.manager.switch_to(SCREEN_MENU)

    def handle_event(self, event) -> None:
        """Route input to active controls based on current game state."""
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self._go_to_menu()

        if self.error_message:
            self.end_menu_button.handle_event(event)
            return

        if self.game_over:
            self.play_again_button.handle_event(event)
            self.end_menu_button.handle_event(event)
            return

        self.input_box.handle_event(event)
        self.submit_button.handle_event(event)
        self.hint_button.handle_event(event)
        self.quit_button.handle_event(event)

    def update(self, delta_time: float) -> None:
        """Update input visuals and trigger timed round transitions."""
        self.input_box.update(delta_time)

        # Move forward once the feedback delay has elapsed.
        if self.waiting_next_round and pygame.time.get_ticks() >= self.next_round_at:
            self._prepare_round()

    def draw(self, surface) -> None:
        """Render gameplay, end-state summary, or error state."""
        draw_vertical_gradient(surface, colors.SKY_TOP, colors.SKY_BOTTOM)
        self.main_panel.draw(surface)

        if self.error_message:
            self._draw_error_state(surface)
            return

        if self.session is None:
            return

        self._draw_status(surface)

        if self.game_over:
            self._draw_end_state(surface)
            return

        self._draw_round_content(surface)

    def _draw_status(self, surface) -> None:
        """Draw top status indicators like round, difficulty, and lives."""
        if self.session is None:
            return

        # During active play we display 1-based round numbers.
        if self.game_over:
            round_number = self.session.current_round
        else:
            round_number = min(self.session.current_round + 1, self.session.total_rounds)

        round_text = self.info_font.render(
            f"Round {round_number}/{self.session.total_rounds}",
            True,
            colors.TEXT_PRIMARY,
        )
        difficulty_text = self.info_font.render(
            f"Difficulty: {format_difficulty_label(self.difficulty)}",
            True,
            colors.TEXT_PRIMARY,
        )

        surface.blit(round_text, (70, 132))
        surface.blit(difficulty_text, (70, 172))

        lives_title = self.info_font.render("Lives:", True, colors.TEXT_PRIMARY)
        surface.blit(lives_title, (700, 132))

        base_x = 790
        for index in range(STARTING_LIVES):
            color = (238, 84, 84) if index < self.session.lives else (222, 205, 205)
            pygame.draw.circle(surface, color, (base_x + index * 34, 150), 13)
            pygame.draw.circle(surface, (255, 255, 255), (base_x + index * 34, 145), 5)

    def _draw_round_content(self, surface) -> None:
        """Draw the active round prompt, controls, and feedback text."""
        title_text = self.title_font.render("Unscramble The Word", True, colors.TEXT_PRIMARY)
        title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 238))
        surface.blit(title_text, title_rect)

        scrambled_display = " ".join(self.scrambled_word.upper())
        word_text = self.word_font.render(scrambled_display, True, colors.TEXT_PRIMARY)
        word_rect = word_text.get_rect(center=(WINDOW_WIDTH // 2, 302))
        surface.blit(word_text, word_rect)

        self.input_box.draw(surface)
        self.submit_button.draw(surface)
        self.hint_button.draw(surface)
        self.quit_button.draw(surface)

        if self.feedback_text:
            feedback_surface = self.small_font.render(self.feedback_text, True, self.feedback_color)
            feedback_rect = feedback_surface.get_rect(center=(WINDOW_WIDTH // 2, 540))
            surface.blit(feedback_surface, feedback_rect)

        if self.waiting_next_round:
            wait_surface = self.small_font.render("Next round loading...", True, colors.TEXT_MUTED)
            wait_rect = wait_surface.get_rect(center=(WINDOW_WIDTH // 2, 574))
            surface.blit(wait_surface, wait_rect)

    def _draw_end_state(self, surface) -> None:
        """Draw summary card and post-game actions."""
        if self.session is None:
            return

        end_panel_rect = pygame.Rect(220, 244, 520, 326)
        pygame.draw.rect(surface, (38, 49, 85), end_panel_rect.move(0, 4), border_radius=26)
        pygame.draw.rect(surface, (255, 255, 255), end_panel_rect, border_radius=26)
        pygame.draw.rect(surface, colors.PANEL_BORDER, end_panel_rect, width=3, border_radius=26)

        title = self.title_font.render("Session Result", True, colors.TEXT_PRIMARY)
        surface.blit(title, title.get_rect(center=(WINDOW_WIDTH // 2, 290)))

        result_line_1 = self.info_font.render(
            f"Correct: {self.session.correct_count}   Wrong: {self.session.wrong_count}",
            True,
            colors.TEXT_PRIMARY,
        )
        result_line_2 = self.info_font.render(
            f"Rounds Played: {self.session.rounds_played}",
            True,
            colors.TEXT_PRIMARY,
        )

        surface.blit(result_line_1, result_line_1.get_rect(center=(WINDOW_WIDTH // 2, 356)))
        surface.blit(result_line_2, result_line_2.get_rect(center=(WINDOW_WIDTH // 2, 396)))

        feedback_surface = self.small_font.render(self.feedback_text, True, self.feedback_color)
        surface.blit(feedback_surface, feedback_surface.get_rect(center=(WINDOW_WIDTH // 2, 432)))

        self.play_again_button.draw(surface)
        self.end_menu_button.draw(surface)

    def _draw_error_state(self, surface) -> None:
        """Render a fallback error message when words cannot be loaded."""
        error_font = pygame.font.SysFont("comicsansms", 34, bold=True)
        error_surface = error_font.render(self.error_message, True, colors.WRONG)
        error_rect = error_surface.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 40))
        surface.blit(error_surface, error_rect)

        self.end_menu_button.draw(surface)
