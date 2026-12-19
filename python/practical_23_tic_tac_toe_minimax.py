"""Practical 23: optimal Tic-Tac-Toe agent using Minimax."""
WIN = ((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6))

def winner(board):
    for a,b,c in WIN:
        if board[a] and board[a] == board[b] == board[c]: return board[a]
    return None

def minimax(board, player, depth=0):
    won = winner(board)
    if won: return (10-depth if won == "X" else depth-10), None
    if " " not in board: return 0, None
    choices = []
    for i, cell in enumerate(board):
        if cell == " ":
            next_board = board.copy(); next_board[i] = player
            score, _ = minimax(next_board, "O" if player == "X" else "X", depth+1)
            choices.append((score, i))
    return (max(choices) if player == "X" else min(choices))

if __name__ == "__main__":
    board = ["X","O","X","O","X"," "," "," ","O"]
    score, move = minimax(board, "X")
    print("Board:", board); print(f"Best X move: {move}; minimax score: {score}")
