# SpellMe Tech Stack

This document explains the main technologies used in SpellMe, what they do, and why they were chosen.

## 1. Programming Language: Python

What it does:
- Python is the language used to write the game logic.
- It handles input, game rules, screen flow, and data handling.

Why we chose it:
- Very readable for beginners.
- Fast to build and test ideas.
- Strong beginner-friendly learning ecosystem.

## 2. Game Framework: Pygame

What it does:
- Pygame provides the window, drawing, keyboard/mouse input, and game loop.
- It lets us build interactive 2D game screens without a heavy engine.

Why we chose it:
- Lightweight and simple for small educational games.
- Great fit for a multi-screen typing game.
- Easier to understand than larger game engines for this project size.

## 3. Data Format: JSON

What it does:
- Stores word lists and game history as plain text data.
- Makes content and saved results easy to read and edit.

Why we chose it:
- Very simple for beginners.
- No database setup needed.
- Works well for local/offline storage.

## 4. Environment Tooling: venv + pip

What it does:
- `venv` creates an isolated Python environment per project.
- `pip` installs required packages (like Pygame).

Why we chose it:
- Standard Python setup.
- Avoids conflicts with global Python packages.
- Easy to reproduce on another machine.

## 5. Packaging Tool (For Windows Build): PyInstaller

What it does:
- Converts the Python app into a Windows executable.
- Supports single-file output for easier sharing.

Why we chose it:
- Common, well-known Python packaging tool.
- Straightforward command-line workflow.
- Matches the project requirement for a simple `.exe` path.

## Summary

The stack is intentionally simple:
- Python + Pygame for readable game development.
- JSON for easy local data.
- venv/pip for clean setup.
- PyInstaller for eventual Windows executable packaging.

This combination keeps the project beginner friendly while still meeting your game goals.
