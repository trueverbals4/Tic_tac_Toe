# Tic-Tac-Toe
# Hoodtronics LLC — Indianapolis, IN

# Requires Python 3.6+ (f-strings). Tested on Python 3.13.
# Run from a terminal (VS Code or PowerShell), not Jupyter: screen clearing needs a terminal.

import os        # needed by clear_screen
import random    # needed by draw_move


def clear_screen():
    # Wipes the terminal so the next board prints at the top.
    os.system("cls" if os.name == "nt" else "clear")


def display_board(board):
    # Clears the screen, then prints the 3x3 board as a grid of boxes.
    clear_screen()
    border = "+-------+-------+-------+"
    blank = "|       |       |       |"
    for row in range(3):          # Loop 1: runs once per board row (0, 1, 2).
        print(border)             # Top edge of this row of boxes.
        print(blank)              # Empty padding line above the values.
        print(f"|   {board[row][0]}   |   {board[row][1]}   |   {board[row][2]}   |")
        print(blank)              # Empty padding line below the values.
    print(border)                 # Bottom edge, printed once after the loop.


def enter_move(board):
    # Asks the player for a move and writes "O" on the board.
    while True:                   # Loop 2: repeats until a valid move is stored.
        try:
            move = int(input("Enter your move (1-9): "))   # Bad text raises ValueError.
            if move < 1 or move > 9:
                print("Invalid move. Please enter a number between 1 and 9.")
                continue          # Out of range: ask again.
            row = (move - 1) // 3     # Position 1-9 becomes row 0-2.
            col = (move - 1) % 3      # Position 1-9 becomes column 0-2.
            if board[row][col] in ["X", "O"]:
                print("Cell already occupied. Choose another move.")
                continue          # Taken cell: ask again.
            board[row][col] = "O"     # Valid move: update the matrix.
            break                 # Leave the loop; the move is done.
        except ValueError:        # Input was not a whole number.
            print("Invalid input. Please enter a number between 1 and 9.")


def make_list_of_free_fields(board):
    # Returns a list of (row, col) tuples for every empty cell.
    free_fields = []
    for row in range(3):          # Loop 3: outer loop walks the rows.
        for col in range(3):      # Loop 4: inner loop walks the columns of that row.
            if board[row][col] not in ["X", "O"]:   # A number means the cell is free.
                free_fields.append((row, col))
    return free_fields            # Empty list means the board is full.


def victory_for(board, sign):
    # Returns True if `sign` ("X" or "O") fills any winning line.
    for row in range(3):          # Loop 5: checks each of the 3 rows.
        if all(board[row][col] == sign for col in range(3)):
            return True
    for col in range(3):          # Loop 6: checks each of the 3 columns.
        if all(board[row][col] == sign for row in range(3)):
            return True
    if all(board[i][i] == sign for i in range(3)):       # Diagonal: top-left to bottom-right.
        return True
    if all(board[i][2 - i] == sign for i in range(3)):   # Diagonal: top-right to bottom-left.
        return True
    return False                  # No line matched.


def draw_move(board):
    # Places the computer's "X" on a random free cell and shows the board.
    free_fields = make_list_of_free_fields(board)
    if free_fields:               # Guard: random.choice fails on an empty list.
        row, col = random.choice(free_fields)   # Pick one (row, col) tuple, then unpack it.
        board[row][col] = "X"                   # Update the matrix.
        display_board(board)      # Redraw first, because it clears the screen.
        print(f"Computer placed an 'X' at position {row * 3 + col + 1}.")   # Message goes under the board.


# Main game loop
# The game alternates between the computer and the player until there is a winner or a tie.

board = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]   # Fresh board: numbers show the free cells.

while True:
    draw_move(board)                          # Computer's turn; shows the board.
    if victory_for(board, "X"):               # Did the computer win?
        print("Computer wins!")
        break                                 # Game over.
    if not make_list_of_free_fields(board):   # Board full with no winner?
        print("It's a tie!")
        break                                 # Game over.
    enter_move(board)                         # Player's turn.
    display_board(board)                      # Show the player's move.
    if victory_for(board, "O"):               # Did the player win?
        print("You win!")
        break                                 # Game over.
    if not make_list_of_free_fields(board):   # Board full with no winner?
        print("It's a tie!")
        break                                 # Game over.