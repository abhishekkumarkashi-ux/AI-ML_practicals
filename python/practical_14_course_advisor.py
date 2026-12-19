"""Practical 14: recommend electives by matching interests and skill tags."""
COURSES = {
    "Computer Vision": {"vision", "python", "linear algebra"},
    "Natural Language Processing": {"language", "python", "statistics"},
    "Robotics": {"robotics", "physics", "python"},
    "Data Mining": {"statistics", "python", "databases"},
}

def recommend(interests, skills, catalog=COURSES):
    profile = {x.strip().lower() for x in interests | skills}
    ranked = [(len(profile & {x.lower() for x in tags}), name)
              for name, tags in catalog.items()]
    return [(name, score) for score, name in sorted(ranked, key=lambda x: (-x[0], x[1])) if score]

if __name__ == "__main__":
    interests, skills = {"vision", "robotics"}, {"python", "linear algebra"}
    print("Recommendations (matches):", recommend(interests, skills))
