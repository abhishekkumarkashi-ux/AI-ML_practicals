"""Practical 28: Bias-variance demonstration using threshold complexity."""


def squared_error(actual, predicted):
    return sum((a - p) ** 2 for a, p in zip(actual, predicted)) / len(actual)


def threshold_predictions(values, threshold):
    return [1 if value >= threshold else 0 for value in values]


if __name__ == "__main__":
    values = [0.1, 0.3, 0.48, 0.52, 0.7, 0.9]
    actual = [0, 0, 0, 1, 1, 1]
    for threshold in (0.2, 0.5, 0.8):
        predicted = threshold_predictions(values, threshold)
        print(threshold, predicted,
              "squared error =", squared_error(actual, predicted))
