"""Practical 23: 3x3 Tic-Tac-Toe Min-Max agent."""

EMPTY = " "


def winner(board):
    lines = (
        board[0:3], board[3:6], board[6:9],
        board[0::3], board[1::3], board[2::3],
        board[0:9:4], board[2:7:2],
    )
    for line in lines:
        if line[0] != EMPTY and len(set(line)) == 1:
            return line[0]
    return None


def minimax(board, maximizing):
    outcome = winner(board)
    if outcome == "O":
        return 10
    if outcome == "X":
        return -10
    if EMPTY not in board:
        return 0

    values = []
    for index, cell in enumerate(board):
        if cell == EMPTY:
            board[index] = "O" if maximizing else "X"
            values.append(minimax(board, not maximizing))
            board[index] = EMPTY
    return max(values) if maximizing else min(values)


def best_move(board):
    best_score = -100
    move = None
    for index, cell in enumerate(board):
        if cell == EMPTY:
            board[index] = "O"
            score = minimax(board, False)
            board[index] = EMPTY
            if score > best_score:
                best_score, move = score, index
    return move


if __name__ == "__main__":
    board = ["X", "X", " ", " ", "O", " ", " ", " ", " "]
    print("Best move:", best_move(board))
