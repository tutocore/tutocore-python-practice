"""Exercise: determine full boxes and leftover items.

Example: 17 items, 5 per box => 3 boxes and 2 items left.
Hint: use // and %.
"""

def pack_items(items: int, capacity: int) -> tuple[int, int]:
    if items < 0 or capacity <= 0:
        raise ValueError("Use non-negative items and positive capacity")
    return items // capacity, items % capacity

if __name__ == "__main__":
    boxes, leftover = pack_items(17, 5)
    print(f"Full boxes: {boxes}; leftover: {leftover}")
