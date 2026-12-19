"""Practical 27: transparent rule-based exam outcome prediction."""
def predict(attendance_pct, internal_pct):
    if not 0 <= attendance_pct <= 100 or not 0 <= internal_pct <= 100:
        raise ValueError("Inputs must be percentages from 0 to 100")
    score = .4*attendance_pct + .6*internal_pct
    if attendance_pct < 60 or internal_pct < 35: outcome="At risk"
    elif score >= 75: outcome="Likely pass with distinction"
    elif score >= 50: outcome="Likely pass"
    else: outcome="At risk"
    return score, outcome

if __name__ == "__main__":
    for row in [(92,88),(74,65),(55,80)]: print(f"Attendance/internal {row}: {predict(*row)}")
