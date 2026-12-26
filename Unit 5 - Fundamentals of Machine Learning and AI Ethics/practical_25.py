"""Practical 25: Simple Gaussian/summary Naive Bayes classifier."""
from collections import Counter, defaultdict
from math import exp, pi, sqrt


class GaussianNaiveBayes:
    def fit(self, rows, labels):
        grouped = defaultdict(list)
        for row, label in zip(rows, labels):
            grouped[label].append(row)
        self.priors = {label: len(items) / len(labels)
                       for label, items in grouped.items()}
        self.stats = {}
        for label, items in grouped.items():
            columns = list(zip(*items))
            self.stats[label] = [(sum(values) / len(values),
                                  self._variance(values)) for values in columns]

    @staticmethod
    def _variance(values):
        mean = sum(values) / len(values)
        return sum((value - mean) ** 2 for value in values) / len(values)

    def predict(self, row):
        scores = {}
        for label, stats in self.stats.items():
            score = self.priors[label]
            for value, (mean, variance) in zip(row, stats):
                variance = variance or 1e-9
                density = exp(-((value - mean) ** 2) / (2 * variance))
                density /= sqrt(2 * pi * variance)
                score *= density
            scores[label] = score
        return max(scores, key=scores.get)


if __name__ == "__main__":
    X = [[1, 20], [2, 21], [8, 40], [9, 42]]
    y = ["no", "no", "yes", "yes"]
    model = GaussianNaiveBayes()
    model.fit(X, y)
    print(model.predict([7, 38]))
