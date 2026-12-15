# TutoCore Python Practice

A free, small collection of Python 3 exercises for beginners. Read a task, try it yourself, then run the reference solution and compare your output. The exercises progress from basic expressions to functions, collections and simple classes.

Companion course: [Python for Beginners on TutoCore](https://www.tutocore.in/tutorials/python).

## Getting started

1. Install Python 3 using the [official downloads page](https://www.python.org/downloads/).
2. Download or clone this repository and open a terminal in its root folder.
3. Check the interpreter using `python --version` (Windows users can also try `py -3 --version`; on Linux/macOS, use `python3 --version` if needed).
4. Run any reference solution with Python 3, for example:

```bash
python 01-python-basics/temperature.py
```

No third-party packages are required. Examples and tests use Python's standard library.

## Exercise map

| Topic | Exercise | Reference solution |
| --- | --- | --- |
| Python basics | Convert Celsius to Fahrenheit | [temperature.py](01-python-basics/temperature.py) |
| Variables and numbers | Calculate a shopping total | [shopping_total.py](02-variables/shopping_total.py) |
| Operators | Divide items into boxes | [boxes.py](03-operators/boxes.py) |
| Conditions | Classify a test score | [score.py](04-conditions/score.py) |
| Loops | Sum numbers in a range | [sum_range.py](05-loops/sum_range.py) |
| Functions | Count vowels in a string | [vowels.py](06-functions/vowels.py) |
| Collections | Count words | [word_counts.py](07-collections/word_counts.py) |
| OOP | Create a simple counter object | [counter.py](08-oop/counter.py) |
| Mini project | Summarize a small gradebook | [gradebook.py](beginner-projects/gradebook.py) |
| Mini project | Score a quiz | [quiz.py](beginner-projects/quiz.py) |

Each reference solution begins with an exercise description. Try solving it without reading the function body first.

## Run the checks

```bash
python -m unittest discover -s tests -v
```

The checks cover both ordinary examples and common edge cases. They are not a substitute for trying new inputs and understanding the code.

## Further reading

- [Official Python tutorial](https://docs.python.org/3/tutorial/)
- [TutoCore Python learning path](https://www.tutocore.in/tutorials/python)

This resource is published by TutoCore. The examples and practice checks were prepared with AI assistance; the included unit tests passed under Python 3.12.
