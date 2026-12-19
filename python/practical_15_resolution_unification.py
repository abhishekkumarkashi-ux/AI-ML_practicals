"""Practical 15: first-order unification and resolution refutation.

Terms are strings (constants/variables) or tuples like ('parent','X','Y').
Uppercase-leading strings denote variables.
"""

def is_var(term): return isinstance(term, str) and term[:1].isupper()

def walk(term, subst):
    while is_var(term) and term in subst: term = subst[term]
    return term

def unify(a, b, subst=None):
    subst = {} if subst is None else dict(subst)
    a, b = walk(a, subst), walk(b, subst)
    if a == b: return subst
    if is_var(a): subst[a] = b; return subst
    if is_var(b): subst[b] = a; return subst
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b) and a[0] == b[0]:
        for x, y in zip(a[1:], b[1:]):
            subst = unify(x, y, subst)
            if subst is None: return None
        return subst
    return None

def apply(term, subst):
    if is_var(term): return apply(subst[term], subst) if term in subst else term
    return tuple([term[0], *(apply(x, subst) for x in term[1:])]) if isinstance(term, tuple) else term

def resolve(clause_a, clause_b):
    """Resolve two clauses represented as signed (positive, atom) literals."""
    for i, (sign_a, atom_a) in enumerate(clause_a):
        for j, (sign_b, atom_b) in enumerate(clause_b):
            if sign_a != sign_b:
                sub = unify(atom_a, atom_b)
                if sub is not None:
                    rest = clause_a[:i] + clause_a[i+1:] + clause_b[:j] + clause_b[j+1:]
                    return [(s, apply(atom, sub)) for s, atom in rest]
    return None

if __name__ == "__main__":
    substitution = unify(("parent", "X", "Y"), ("parent", "alice", "bob"))
    print("Unifier:", substitution)
    # Knowledge: human(Socrates), not human(x) OR mortal(x); query mortal(Socrates).
    c1 = [(True, ("human", "socrates"))]
    c2 = [(False, ("human", "X")), (True, ("mortal", "X"))]
    negated_query = [(False, ("mortal", "socrates"))]
    r1 = resolve(c2, c1); r2 = resolve(r1, negated_query)
    print("Resolvents:", r1, "then", r2, "=> theorem proved" if r2 == [] else "")
