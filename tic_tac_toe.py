
board = [" " for i in range(9)]

def display_board():
    print()
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("---------")

def check_winner():
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return None

player = "X"

print("Welcome to Tic Tac Toe!")
print("Enter positions from 1 to 9")

while True:
    display_board()

    try:
        position = int(input(f"Player {player}, enter position (1-9): "))
    except ValueError:
        print("Please enter a number!")
        continue

    if position < 1 or position > 9:
        print("Invalid position! Try again.")
        continue

    if board[position - 1] != " ":
        print("Position already taken! Try again.")
        continue

    board[position - 1] = player

    if check_winner():
        display_board()
        print("Player", player, "Wins!")
        break

    if " " not in board:
        display_board()
        print("It's a Draw!")
        break

    player = "O" if player == "X" else "X"