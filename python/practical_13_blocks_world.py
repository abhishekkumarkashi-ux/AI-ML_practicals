"""Practical 13: validate a Blocks World state represented by support pairs."""
from collections import Counter

def validate(blocks, on, on_table):
    """Return (is_valid, explanation). Every block has one support and no cycles."""
    if len(set(blocks)) != len(blocks): return False, "Block names must be unique"
    if set(on_table) - set(blocks): return False, "Unknown block on table"
    if any(a not in blocks or b not in blocks or a == b for a, b in on):
        return False, "Invalid on(a,b) relation"
    supports = Counter(a for a, _ in on) + Counter(on_table)
    if any(supports[b] != 1 for b in blocks): return False, "Each block must have exactly one support"
    if len({a for a, _ in on}) != len(on): return False, "A block cannot support multiple blocks"
    above = {a: b for a, b in on}
    for start in blocks:
        seen, cur = set(), start
        while cur in above:
            if cur in seen: return False, "Cycle in the stacking relations"
            seen.add(cur); cur = above[cur]
    return True, "Valid state"

if __name__ == "__main__":
    blocks = ["A", "B", "C"]
    state = [("A", "B"), ("B", "C")]
    ok, message = validate(blocks, state, ["C"])
    print(f"State on={state}, on_table=['C']: {message}")
    assert ok
