"""Exercise: classify a score using if/elif/else.

Use this example's simplified cutoffs, not a real school's grading system.
90-100: Excellent; 60-89: Passed; 0-59: Practice needed.
"""

def classify_score(score: int) -> str:
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100")
    if score >= 90:
        return "Excellent"
    elif score >= 60:
        return "Passed"
    else:
        return "Practice needed"

if __name__ == "__main__":
    for sample in (95, 75, 45):
        print(sample, classify_score(sample))
