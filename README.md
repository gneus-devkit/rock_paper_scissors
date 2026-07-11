# Rock Paper Scissors

A simple command-line Rock Paper Scissors game built with Python.

## Description

This is a classic Rock Paper Scissors game where you play against the computer. The game keeps track of your wins, losses, and draws as you continue playing.

## Features

- Play Rock, Paper, or Scissors against the computer
- Computer makes random choices
- Score tracking (wins, losses, and draws)
- Input validation for invalid choices
- Case-insensitive input handling

## How to Play

1. Run the game using Python
2. Type your choice when prompted: `rock`, `paper`, or `scissors`
3. The computer will randomly select its choice
4. The winner is determined based on classic Rock Paper Scissors rules:
   - Rock beats Scissors
   - Paper beats Rock
   - Scissors beats Paper
5. Game continues until you decide to stop

## Requirements

- Python 3.x
- No external dependencies (uses only the standard `random` module)

## Running the Game

```bash
python rock_paper_scissors.py
```

## Example Output

```
Rock, Paper, or Scissors?
paper
User Wins!!!
Wins: 1
Losses: 0
Draw: 0
```

## Project Structure

```
rock_paper_scissors/
├── rock_paper_scissors.py  # Main game file
├── README.md               # This file
└── LICENSE                 # MIT License
```

## License

This project is open source and available under the MIT License.
