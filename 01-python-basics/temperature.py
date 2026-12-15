"""Exercise: convert a Celsius temperature to Fahrenheit.

Input: a numeric temperature.
Example: 20 Celsius becomes 68 Fahrenheit.
Hint: multiply by 9/5 and add 32.
"""

def celsius_to_fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32

if __name__ == "__main__":
    print(f"{celsius_to_fahrenheit(20):g} F")
