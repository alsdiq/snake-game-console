# 🐍 Console Snake Game

A classic Snake game running entirely in the terminal, built with Python using object-oriented programming principles.

## Features

- Smooth console rendering
- Arrow keys and WASD controls
- Progressive difficulty — speeds up as you level up
- Score tracking and level system
- Pause / Resume support
- Works on Windows, Linux, and macOS

## How to Run

```bash
python snake.py
```

No external dependencies required — pure Python standard library.

## Controls

| Key | Action |
|-----|--------|
| `W` / `↑` | Move Up |
| `S` / `↓` | Move Down |
| `A` / `←` | Move Left |
| `D` / `→` | Move Right |
| `P` | Pause / Resume |
| `R` | Restart (after game over) |
| `Q` | Quit |

## Scoring

- Each food eaten = **10 × current level** points
- Level increases every 50 points
- Speed increases with each level

## Technical Details

- **Language:** Python 3.x
- **Architecture:** OOP — `SnakeGame` class handles game state, collision detection, rendering, and input
- **Collision detection:** Wall and self-collision checks on every step
- **Cross-platform input:** Uses `msvcrt` on Windows, `tty`/`termios` on Unix

## Author

Alsidiq Ahmed — github.com/alsdiq
