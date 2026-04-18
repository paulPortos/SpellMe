# SpellMe Folder Structure (Beginner Friendly)

This guide explains what each folder is for in plain language.

## Big Picture

Think of the project as 4 main parts:
- `assets`: things the game uses to look good.
- `data`: words and saved game results.
- `src`: all the Python code that makes the game work.
- `docs`: written guides for humans.

## Root Folders

## `assets/`
What it contains (concept):
- Visual and style resources used by the game.

Why this folder exists:
- Keeps non-code resources separate from code.
- Makes it easier to swap artwork later.

Common examples:
- Fonts
- Images

## `data/`
What it contains (concept):
- Game content and saved local records.

Why this folder exists:
- Lets you update game words without changing code.
- Stores permanent history for the single player.

Common examples:
- Word lists by difficulty
- History storage

## `src/`
What it contains (concept):
- The full game logic and UI behavior.

Why this folder exists:
- Keeps code organized in one place.
- Makes features easier to find and edit.

## `docs/`
What it contains (concept):
- Project documentation and planning notes.

Why this folder exists:
- Helps beginners understand the project quickly.
- Keeps setup and architecture notes in one place.

## Folders Inside `src/`

## `screens/`
What it contains (concept):
- One class per game screen/page.

Why this folder exists:
- Each screen has a clear responsibility.
- Navigation is easier to manage.

Examples of responsibilities:
- Menu screen
- Difficulty screen
- Game screen
- History screen

## `ui/`
What it contains (concept):
- Reusable visual building blocks.

Why this folder exists:
- Avoids repeating the same UI code in every screen.
- Makes the UI consistent.

Examples of responsibilities:
- Buttons
- Input boxes
- Panels/cards

## `services/`
What it contains (concept):
- Classes that load/save data for the game.

Why this folder exists:
- Keeps data logic separate from screen drawing logic.
- Makes data changes safer and simpler.

Examples of responsibilities:
- Loading words
- Saving history records

## `models/`
What it contains (concept):
- Simple objects that represent game state.

Why this folder exists:
- Keeps round/lives/correct-wrong values in one clean structure.
- Makes game rules easier to reason about.

Example of responsibility:
- Current game session state

## `utils/`
What it contains (concept):
- Shared helpers and constants used in many places.

Why this folder exists:
- Prevents copy-paste code.
- Keeps common values centralized.

Examples of responsibilities:
- Color constants
- Global game constants (rounds, lives)
- Helper functions

## How The Pieces Work Together

Simple flow:
1. `src/main.py` starts the app.
2. `screens/` shows the current screen.
3. `ui/` draws reusable controls on that screen.
4. `services/` loads words and saves history.
5. `models/` keeps current game state.
6. `data/` stores words and results on disk.

## Beginner Rule Of Thumb

If you are adding a feature, ask this:
- "Is this a full page?" -> put logic in `screens/`
- "Is this a reusable widget?" -> put it in `ui/`
- "Is this loading or saving data?" -> put it in `services/`
- "Is this game state shape?" -> put it in `models/`
- "Is this shared helper/constant?" -> put it in `utils/`
