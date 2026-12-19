"""Practical 24: Alpha-Beta pruning with node-count comparison to Minimax."""
TREE = {"A": ["B","C"], "B": ["D","E"], "C": ["F","G"]}
VALUES = {"D":3,"E":5,"F":2,"G":9}

def minimax(node, maximizing, counts):
    counts[0] += 1
    if node not in TREE: return VALUES[node]
    vals = [minimax(c, not maximizing, counts) for c in TREE[node]]
    return max(vals) if maximizing else min(vals)

def alpha_beta(node, maximizing, alpha, beta, counts):
    counts[0] += 1
    if node not in TREE: return VALUES[node]
    best = float("-inf") if maximizing else float("inf")
    for child in TREE[node]:
        val = alpha_beta(child, not maximizing, alpha, beta, counts)
        if maximizing: best=max(best,val); alpha=max(alpha,best)
        else: best=min(best,val); beta=min(beta,best)
        if beta <= alpha: break
    return best

if __name__ == "__main__":
    full, pruned = [0], [0]
    print("Minimax value:", minimax("A",True,full), "nodes:", full[0])
    print("Alpha-Beta value:", alpha_beta("A",True,float("-inf"),float("inf"),pruned), "nodes:", pruned[0])
