"""Exercise: create an object that stores and increments its own count."""

class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def reset(self):
        self.value = 0

if __name__ == "__main__":
    first = Counter()
    second = Counter()
    first.increment()
    first.increment()
    print(first.value, second.value)
