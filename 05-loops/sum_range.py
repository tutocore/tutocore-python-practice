"""Exercise: add all integers from 1 through n using a loop.

Example: n=5 => 15. n=0 => 0.
"""

def sum_to(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    total = 0
    for number in range(1, n + 1):
        total += number
    return total

if __name__ == "__main__":
    print(sum_to(5))
