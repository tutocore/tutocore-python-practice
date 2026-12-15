"""Exercise: count space-separated words using a dictionary.

Ignore case. Punctuation is deliberately not removed in this simple version.
Example: "Python python code" => {"python": 2, "code": 1}.
"""

def word_counts(text: str) -> dict[str, int]:
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts

if __name__ == "__main__":
    print(word_counts("Python python code"))
