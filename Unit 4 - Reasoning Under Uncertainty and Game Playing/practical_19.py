"""Practical 19: Bayes' theorem for a diagnostic scenario."""


def bayes(p_disease, p_positive_given_disease, p_positive_given_no_disease):
    p_positive = (p_positive_given_disease * p_disease +
                  p_positive_given_no_disease * (1 - p_disease))
    posterior = (p_positive_given_disease * p_disease) / p_positive
    return p_positive, posterior


if __name__ == "__main__":
    p_positive, posterior = bayes(0.01, 0.95, 0.05)
    print(f"P(Positive)={p_positive:.4f}")
    print(f"P(Disease|Positive)={posterior:.4f}")
