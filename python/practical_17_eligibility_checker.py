"""Practical 17: configurable rule-based eligibility examples."""
RULES = {
    "vote": lambda age, **_: age >= 18,
    "drive": lambda age, license=False, **_: age >= 18 and license,
    "employment": lambda age, work_authorized=True, **_: age >= 16 and work_authorized,
}

def check(age, **facts):
    if age < 0: raise ValueError("Age cannot be negative")
    return {name: rule(age=age, **facts) for name, rule in RULES.items()}

if __name__ == "__main__":
    print("Illustrative rules for age 19, licensed:", check(19, license=True))
