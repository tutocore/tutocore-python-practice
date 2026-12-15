"""Exercise: calculate a total using integer prices and quantities.

Example: 25 x 4 = 100.
Use whole-number prices for this beginner exercise.
"""

def shopping_total(price: int, quantity: int) -> int:
    if price < 0 or quantity < 0:
        raise ValueError("Price and quantity must be non-negative")
    return price * quantity

if __name__ == "__main__":
    print(shopping_total(25, 4))
