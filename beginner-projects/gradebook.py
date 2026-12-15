"""Mini project: calculate mean, minimum and maximum of numeric scores.

Return None for an empty list rather than dividing by zero.
Scores outside 0-100 are invalid.
"""

def summarize_scores(scores: list[float]) -> dict[str, float] | None:
    if not scores:
        return None
    if any(not 0 <= score <= 100 for score in scores):
        raise ValueError("Scores must be between 0 and 100")
    return {
        "average": sum(scores) / len(scores),
        "minimum": min(scores),
        "maximum": max(scores),
    }

if __name__ == "__main__":
    print(summarize_scores([70, 80, 90]))
