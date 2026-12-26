"""Practical 21: Confidence-factor calculation."""


def combine_evidence(rule_cf, evidence_cf):
    return rule_cf * evidence_cf


def combine_alternative(cf1, cf2):
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 - cf1 * cf2
    if cf1 < 0 and cf2 < 0:
        return cf1 + cf2 + cf1 * cf2
    return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))


if __name__ == "__main__":
    cf = combine_evidence(0.8, 0.9)
    print("Rule confidence:", cf)
    print("Combined alternatives:", combine_alternative(cf, 0.6))
