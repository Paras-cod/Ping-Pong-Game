# 🏓 Ping Pong Game

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
![Made with Turtle](https://img.shields.io/badge/Made%20with-Turtle-4B8BBE?style=flat-square)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat-square)

A classic two-player Ping Pong game built from scratch in Python using the built-in `turtle` graphics module — featuring real-time score tracking, paddle-based ball physics, and a clean retro black-and-white aesthetic.

<!-- Add a screenshot or short GIF of the gameplay here -->

## 📋 Table of Contents
- [About the Project](#-about-the-project)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Getting Started](#-getting-started)
- [How to Play](#-how-to-play)
- [Project Structure](#-project-structure)
- [Concepts Practiced](#-concepts-practiced)
- [Future Improvements](#-future-improvements)
- [Contributing](#-contributing)
- [License](#-license)
- [Author](#-author)

## 📖 About the Project

This is a recreation of the arcade classic **Pong**, built as a hands-on project to practice object-oriented programming, event handling, and real-time game loops in Python. Two players compete locally, controlling paddles on opposite sides of the screen to keep a bouncing ball in play while trying to score past their opponent.

## ✨ Features

- 🎮 Local two-player mode — no extra setup needed
- 🧱 Paddle and wall collision detection with bounce physics
- 🔢 Live-updating scoreboard for both players
- 🖤 Minimal retro-style black-and-white visuals
- ⚡ Zero external dependencies — runs entirely on Python's standard library

## 🛠 Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3 |
| Graphics | [`turtle`](https://docs.python.org/3/library/turtle.html) (standard library) |

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed — [download here](https://www.python.org/downloads/)
- Tkinter support (bundled with most Python installs; on Linux, install it with `sudo apt-get install python3-tk` if the game window fails to open)

### Installation

1. Clone the repository
   ```bash
   git clone https://github.com/Paras-cod/Ping-Pong-Game.git
   ```
2. Move into the project directory
   ```bash
   cd Ping-Pong-Game
   ```
3. Run the game
   ```bash
   python Main.py
   ```
   > Use `python3 Main.py` if your system's default `python` command points to Python 2.

## 🎮 How to Play

| Player | Move Up | Move Down |
|---|---|---|
| **Player 1** (Left Paddle) | `W` | `S` |
| **Player 2** (Right Paddle) | `↑` Up Arrow | `↓` Down Arrow |

- The ball bounces automatically off the top/bottom walls and off either paddle.
- If a player misses the ball, their opponent scores a point.
- There's no built-in win condition — play to whatever target score you like!

## 📁 Project Structure

```
Ping-Pong-Game/
├── Main.py         # Game loop — screen setup, key bindings, and collision logic
├── paddle.py       # Paddle class — movement and shape
├── ball.py         # Ball class — movement and bounce physics
├── scoreboad.py    # Scoreboard class — tracks and displays live scores
└── README.md       # Project documentation
```

## 🧠 Concepts Practiced

- Object-oriented programming (custom classes inheriting from `Turtle`)
- Event-driven programming with keyboard listeners
- Frame-based game loops and manual screen refresh control
- Basic collision detection using coordinate distance checks

## 🔮 Future Improvements

- [ ] Add a single-player mode with a computer-controlled paddle
- [ ] Add sound effects for paddle hits and scoring
- [ ] Display a "Game Over" screen once a target score is reached
- [ ] Gradually increase ball speed as a rally continues
- [ ] Fix scoreboard logic so points accumulate correctly across a match

## 🤝 Contributing

Contributions, suggestions, and feature requests are welcome! Feel free to open an [issue](https://github.com/Paras-cod/Ping-Pong-Game/issues) or submit a pull request.

## 📄 License

This project currently has no license attached. If you'd like others to be able to freely use or build on this code, consider adding an [MIT License](https://choosealicense.com/licenses/mit/).

## 👤 Author

**Paras**
GitHub: [@Paras-cod](https://github.com/Paras-cod)
