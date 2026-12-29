# Tic-Tac-Toe

A terminal Tic-Tac-Toe game written in plain Python.
You play "O" against a computer that plays "X" on random free cells.

Hoodtronics LLC — Indianapolis, IN

## Run it

1. Install Python 3.6 or newer. It was tested on Python 3.13.
2. Open a terminal in this folder, such as VS Code or PowerShell.
3. Run `python tic_tac_toe.py`.

Do not run it in Jupyter. The screen clearing needs a real terminal.

## How to play

- The computer moves first and places an "X".
- Type a number from 1 to 9 to place your "O" on that cell.
- The first to fill a row, column, or diagonal wins.
- A full board with no winner is a tie.
- Bad input or a taken cell asks you again.

## What it shows

This is a small study program. Each part is a building block.

- Functions for drawing, moving, and checking for a win.
- A list of lists as a 3 by 3 board.
- Tuples for free cell positions.
- Loops, including nested loops and a `while` loop.
- Exception handling with `try` and `except ValueError`.
- Floor division and modulo to turn a position into a row and column.

## Files

- `tic_tac_toe.py` is the whole game.
- `LICENSE` is the MIT License.

## License

Released under the MIT License. See `LICENSE`.
