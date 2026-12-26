"""Practical 24: Alpha-Beta pruning with a Tic-Tac-Toe-style tree."""

nodes_visited = 0


def evaluate(state):
    if state in {"win": "win"}:
        return 10
    return state


def alpha_beta(depth, index, values, maximizing, alpha, beta):
    global nodes_visited
    nodes_visited += 1
    if depth == 0:
        return values[index]

    if maximizing:
        value = float("-inf")
        for child in (2 * index, 2 * index + 1):
            value = max(value, alpha_beta(depth - 1, child, values, False, alpha, beta))
            alpha = max(alpha, value)
            if beta <= alpha:
                break
        return value

    value = float("inf")
    for child in (2 * index, 2 * index + 1):
        value = min(value, alpha_beta(depth - 1, child, values, True, alpha, beta))
        beta = min(beta, value)
        if beta <= alpha:
            break
    return value


if __name__ == "__main__":
    leaves = [3, 5, 6, 9, 1, 2, 0, -1]
    print("Alpha-Beta result:", alpha_beta(3, 0, leaves, True,
                                           float("-inf"), float("inf")))
    print("Nodes visited:", nodes_visited)
