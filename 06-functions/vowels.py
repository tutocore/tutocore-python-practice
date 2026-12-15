"""Exercise: write a function that counts English vowels (a, e, i, o, u).

The function is case-insensitive. The letter y is not counted here.
Example: "Hello" => 2.
"""

def count_vowels(text: str) -> int:
    count = 0
    for char in text.lower():
        if char in "aeiou":
            count += 1
    return count

if __name__ == "__main__":
    print(count_vowels("Hello"))
