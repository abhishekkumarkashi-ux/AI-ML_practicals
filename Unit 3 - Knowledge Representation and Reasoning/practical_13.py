"""Practical 13: Blocks World state validation."""


def valid_blocks_world(on_table, on, clear):
    base = set(on_table)
    supporting = {upper for upper, _ in on}
    supported = {lower for _, lower in on}

    if base & supporting:
        return False
    if len({upper for upper, _ in on}) != len(on):
        return False
    if any(lower not in base and lower not in supporting for _, lower in on):
        return False
    from collections import Counter

    if any(count > 1 for count in Counter(lower for _, lower in on).values()):
        return False
    return True


if __name__ == "__main__":
    print(valid_blocks_world({"A", "B"}, {("C", "A"), ("D", "C")}, {"B", "D"}))
    print(valid_blocks_world({"A"}, {("B", "A"), ("C", "A")}, {"B", "C"}))
