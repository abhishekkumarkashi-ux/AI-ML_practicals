"""Practical 27: Student exam outcome prediction."""


def predict(attendance, internal_marks):
    score = attendance * 0.4 + internal_marks * 0.6
    if attendance >= 75 and internal_marks >= 40:
        return "Pass" if score >= 50 else "Pass"
    return "Fail" if score < 50 else "Review"


if __name__ == "__main__":
    print(predict(85, 78))
    print(predict(55, 45))
