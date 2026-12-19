"""Practical 21: combine independent positive confidence factors."""

def combine_cf(values):
    """MYCIN-style combination for two positive supports: x+y(1-x)."""
    result = 0.0
    for value in values:
        if not -1 <= value <= 1: raise ValueError("CF must be in [-1, 1]")
        if value < 0: raise ValueError("This demonstration combines positive evidence only")
        result = result + value * (1-result)
    return result

if __name__ == "__main__":
    rules = {"fever": .7, "cough": .6, "exposure": .5}
    cf = combine_cf(rules.values())
    print("Rule confidence inputs:", rules)
    print(f"Combined support = {cf:.3f} ({cf:.1%})")
