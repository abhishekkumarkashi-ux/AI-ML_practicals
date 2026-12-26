"""Practical 17: Legal eligibility checker."""


def voting_eligible(age, citizen):
    return citizen and age >= 18


def driving_eligible(age, learner, license_exam_passed):
    return (learner and age >= 16) or (license_exam_passed and age >= 18)


def employment_eligible(age, minimum_education):
    return age >= 18 and minimum_education


if __name__ == "__main__":
    print("Voting:", voting_eligible(20, True))
    print("Driving:", driving_eligible(17, True, False))
    print("Employment:", employment_eligible(21, True))
