# Alien Invasion

A classic 2D arcade space shooter built with Python and Pygame. Pilot your starship along the bottom of the screen, shoot down waves of descending alien fleets, and survive as each cleared level increases the speed and point rewards.

## Features

- **Dynamic Alien Fleets**: Automatically arranges rows of aliens to fit the `1200x800` game window, sweeping horizontally and dropping down whenever the fleet reaches a screen edge.
- **Progressive Difficulty**: Clearing an entire fleet advances you to the next level, increasing ship, bullet, and alien speeds (`1.1x`) along with alien point values (`1.5x`).
- **Live Scoreboard HUD**: Tracks your current score, session high score, current level, and remaining lives (displayed as ship icons in the top-left corner).
- **Interactive Menu**: Includes a clickable **Play** button to start or restart after losing all ships.

## Controls

| Input | Action |
| :--- | :--- |
| `←` / `→` (Left / Right Arrow) | Move ship left or right |
| `Space` | Fire a bullet (up to 3 active bullets on screen) |
| **Left Click** on `Play` | Start / restart the game |
| `Q` (or close window) | Quit the game |

## Prerequisites

- Python 3.x
- [Pygame](https://www.pygame.org/)

## Getting Started

1. **Clone the repository**
   ```bash
   git clone https://github.com/WhiteDoor6767/alieninvasion-game.git
   cd alieninvasion-game
   ```

2. **Install Pygame**
   ```bash
   pip install pygame
   ```
   *(Use `pip3` if needed on your system.)*

3. **Run the game**
   ```bash
   python alien_invasion.py
   ```
   *(Run from the repository root directory so the relative `images/` sprite paths resolve properly.)*

## Project Structure

```text
alieninvasion-game/
├── alien_invasion.py   # Entry point and main Pygame loop
├── settings.py         # Screen, ship, bullet, alien, and scaling settings
├── game_functions.py   # Event handling, fleet spawning, collisions, and rendering
├── game_stats.py       # Session stats (lives, score, high score, level)
├── scoreboard.py       # HUD rendering for score, high score, level, and ships
├── ship.py             # Player ship sprite and movement logic
├── alien.py            # Alien sprite and horizontal/edge movement
├── bullet.py           # Bullet sprite and upward movement
├── button.py           # Play button UI component
└── images/
    ├── ship.bmp        # Player ship sprite
    └── alien.bmp       # Alien sprite
```

## Customization

You can tweak gameplay settings directly in `settings.py`, including:
- Window dimensions (`screen_width`, `screen_height`) and background color (`bg_color`)
- Ship lives (`ship_limit`) and movement speed (`ship_speed_factor`)
- Bullet size, color, speed, and max on-screen count (`bullets_allowed`)
- Fleet drop speed (`fleet_drop_speed`), speed multiplier (`speedup_scale`), and score multiplier (`score_scale`)
