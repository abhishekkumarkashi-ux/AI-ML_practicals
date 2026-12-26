"""Practical 26: Min-Max scaling and standardization."""


def min_max_scale(values):
    low, high = min(values), max(values)
    span = high - low
    return [0.0 if span == 0 else (value - low) / span for value in values]


def standardize(values):
    mean = sum(values) / len(values)
    variance = sum((value - mean) ** 2 for value in values) / len(values)
    std = variance ** 0.5
    return [0.0 if std == 0 else (value - mean) / std for value in values]


if __name__ == "__main__":
    data = [10, 20, 30, 40, 50]
    print("Min-Max:", min_max_scale(data))
    print("Standardized:", standardize(data))
