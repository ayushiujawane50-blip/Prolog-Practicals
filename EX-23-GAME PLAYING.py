# Tic Tac Toe using Minimax Algorithm
board = [" "] * 9

def display_board():
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("--+---+--")


def check_winner():
    lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in lines:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None


def minimax(maximizing):
    winner = check_winner()

    if winner == "X":
        return 1
    if winner == "O":
        return -1
    if " " not in board:
        return 0

    scores = []

    for i in range(9):
        if board[i] == " ":
            board[i] = "X" if maximizing else "O"
            scores.append(minimax(not maximizing))
            board[i] = " "

    return max(scores) if maximizing else min(scores)


def best_move():
    best_score = -100
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    return move


print("Tic Tac Toe Game")
print("Player = O, Computer = X")

while not check_winner() and " " in board:
    display_board()

    position = int(input("Enter position (1-9): ")) - 1

    if position < 0 or position > 8:
        print("Invalid position")
        continue

    if board[position] != " ":
        print("Position already occupied")
        continue

    board[position] = "O"

    if check_winner() or " " not in board:
        break

    move = best_move()
    board[move] = "X"

    print("Computer selected:", move + 1)

display_board()

winner = check_winner()

if winner:
    print("Winner:", winner)
else:
    print("Game Draw")
