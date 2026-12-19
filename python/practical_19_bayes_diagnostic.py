"""Practical 19: Bayes theorem for a hypothetical diagnostic test."""

def posterior(prior, sensitivity, specificity):
    if not all(0 <= x <= 1 for x in (prior, sensitivity, specificity)):
        raise ValueError("Probabilities must be between 0 and 1")
    p_positive = sensitivity * prior + (1 - specificity) * (1 - prior)
    p_negative = 1 - p_positive
    return {"P(disease|positive)": sensitivity * prior / p_positive if p_positive else None,
            "P(disease|negative)": (1-sensitivity)*prior/p_negative if p_negative else None,
            "P(positive)": p_positive}

if __name__ == "__main__":
    result = posterior(prior=.01, sensitivity=.95, specificity=.90)
    for label, value in result.items(): print(f"{label} = {value:.4f}")
    print("Illustrative inputs only; not medical guidance.")
