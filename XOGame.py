
board = ["1", "2", "3",
         "4", "5", "6",
         "7", "8", "9"]

def print_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()


def check_win(player):
    winning_options = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for a, b, c in winning_options:
        if board[a] == board[b] == board[c] == player:
            return True

    return False


player = "X"
turns = 0

while turns < 9:

    print_board()

    choice = input(f"Player {player}, choose a number (1-9): ")

    if not choice.isdigit() or not 1 <= int(choice) <= 9:
        print("Invalid choice. Try again!")
        continue

    position = int(choice) - 1

    if board[position] in ["X", "O"]:
        print("This position is taken. Try again!")
        continue

    board[position] = player
    turns += 1

    if check_win(player):
        print_board()
        print(f"Player {player} wins!")
        break

    if turns == 9:
        print_board()
        print("It's a draw!")
        break

    if player == "X":
        player = "O"
    else:
        player = "X"
