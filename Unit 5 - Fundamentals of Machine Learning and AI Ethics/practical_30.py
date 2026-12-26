"""Practical 30: Rule/distance-based loan approval and metrics."""
from math import sqrt


def loan_rule(income, credit_score, debt_ratio):
    return credit_score >= 650 and debt_ratio <= 0.4 and income >= 30000


def precision_recall_f1(actual, predicted):
    tp = sum(a == 1 and p == 1 for a, p in zip(actual, predicted))
    fp = sum(a == 0 and p == 1 for a, p in zip(actual, predicted))
    fn = sum(a == 1 and p == 0 for a, p in zip(actual, predicted))
    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
    return precision, recall, f1


if __name__ == "__main__":
    applicants = [
        (50000, 720, 0.25),
        (28000, 680, 0.35),
        (40000, 620, 0.30),
        (35000, 700, 0.45),
    ]
    predicted = [1 if loan_rule(*applicant) else 0 for applicant in applicants]
    actual = [1, 0, 0, 0]
    print("Predictions:", predicted)
    print("Precision, recall, F1:",
          precision_recall_f1(actual, predicted))
