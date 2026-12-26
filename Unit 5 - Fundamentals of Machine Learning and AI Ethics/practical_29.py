"""Practical 29: Confusion matrix and classifier accuracy."""


def confusion_matrix(actual, predicted):
    tp = sum(a == 1 and p == 1 for a, p in zip(actual, predicted))
    tn = sum(a == 0 and p == 0 for a, p in zip(actual, predicted))
    fp = sum(a == 0 and p == 1 for a, p in zip(actual, predicted))
    fn = sum(a == 1 and p == 0 for a, p in zip(actual, predicted))
    return {"TP": tp, "TN": tn, "FP": fp, "FN": fn}


def accuracy(matrix):
    return (matrix["TP"] + matrix["TN"]) / sum(matrix.values()) * 100


if __name__ == "__main__":
    matrix = confusion_matrix([1, 0, 1, 1, 0, 0],
                              [1, 0, 1, 0, 1, 0])
    print(matrix)
    print(f"Accuracy: {accuracy(matrix):.2f}%")
