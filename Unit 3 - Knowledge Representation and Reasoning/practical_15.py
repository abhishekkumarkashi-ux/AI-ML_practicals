"""Practical 15: Simple resolution and unification demonstration."""
import itertools


def unify(a, b, subst=None):
    subst = {} if subst is None else dict(subst)
    a = apply_substitution(a, subst)
    b = apply_substitution(b, subst)
    if a == b:
        return subst
    if isinstance(a, str) and a.islower() and a not in ("man", "mortal"):
        subst[a] = b
        return subst
    if isinstance(b, str) and b.islower() and b not in ("man", "mortal"):
        subst[b] = a
        return subst
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b):
        for ai, bi in zip(a, b):
            subst = unify(ai, bi, subst)
            if subst is None:
                return None
        return subst
    return None


def apply_substitution(term, subst):
    if isinstance(term, tuple):
        return tuple(apply_substitution(item, subst) for item in term)
    return subst.get(term, term)


def resolve(clause1, clause2):
    for lit1 in clause1:
        complement1 = lit1[1:] if lit1.startswith("~") else "~" + lit1
        for lit2 in clause2:
            if lit2 == complement1:
                return (set(clause1) - {lit1}) | (set(clause2) - {lit2})
    return None


if __name__ == "__main__":
    print("Unification:", unify(("Man", "x"), ("Man", "socrates")))
    clauses = [{"~Man(socrates)"}, {"~Human(x)", "Man(x)"}, {"Human(socrates)"}]
    resolved = resolve({"~Man(socrates)"}, {"~Human(x)", "Man(x)"})
    print("Resolution result:", resolved)
