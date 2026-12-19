"""Practical 16: semantic network plus forward chaining over Horn rules."""
FACTS = {("is_a", "robin", "bird"), ("has_part", "bird", "wings"),
         ("is_a", "tweety", "bird"), ("can", "bird", "fly")}
RULES = [([("is_a", "?x", "bird"), ("can", "bird", "fly")], ("can", "?x", "fly")),
         ([ ("is_a", "?x", "bird"), ("has_part", "bird", "wings")], ("has_part", "?x", "wings"))]

def forward_chain(facts, rules):
    facts = set(facts); changed = True
    while changed:
        changed = False
        for premises, conclusion in rules:
            variables = {v for atom in premises for v in atom if isinstance(v, str) and v.startswith("?")}
            domains = {v: {x for fact in facts for x in fact} for v in variables}
            from itertools import product
            for values in product(*(domains[v] for v in sorted(variables))):
                binding = dict(zip(sorted(variables), values))
                ground = lambda atom: tuple(binding.get(x, x) for x in atom)
                if all(ground(p) in facts for p in premises):
                    item = ground(conclusion)
                    if item not in facts: facts.add(item); changed = True
    return facts

if __name__ == "__main__":
    result = forward_chain(FACTS, RULES)
    for fact in sorted(result): print(fact)
