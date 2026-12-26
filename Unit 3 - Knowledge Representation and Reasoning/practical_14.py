"""Practical 14: University elective course advisor."""

COURSES = {
    "AI": {"python", "math", "logic"},
    "Machine Learning": {"python", "statistics", "math"},
    "Web Development": {"html", "javascript", "design"},
    "Cyber Security": {"networking", "linux", "python"},
    "Data Analytics": {"sql", "statistics", "python"},
}


def recommend(student_skills):
    skills = set(student_skills)
    ranked = []
    for course, requirements in COURSES.items():
        score = len(skills & requirements)
        if score:
            ranked.append((score, course))
    return [course for _, course in sorted(ranked, reverse=True)]


if __name__ == "__main__":
    print(recommend(["python", "statistics", "math", "sql"]))
