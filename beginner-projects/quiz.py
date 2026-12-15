"""Mini project: compare submitted answers with an answer key.

Compare ignoring case and surrounding whitespace.
Require exactly one answer for each question.
"""

def score_quiz(key: list[str], answers: list[str]) -> int:
    if len(key) != len(answers):
        raise ValueError("Number of answers must match the key")
    return sum(expected.strip().casefold() == given.strip().casefold()
               for expected, given in zip(key, answers))

if __name__ == "__main__":
    print(f"Score: {score_quiz(['B', 'C', 'A'], ['b', 'C', 'D'])}/3")
