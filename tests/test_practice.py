import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

def load(relative_path):
    path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class PracticeTests(unittest.TestCase):
    def test_temperature(self):
        f = load("01-python-basics/temperature.py").celsius_to_fahrenheit
        self.assertEqual(f(20), 68)
        self.assertEqual(f(-40), -40)

    def test_shopping(self):
        f = load("02-variables/shopping_total.py").shopping_total
        self.assertEqual(f(25, 4), 100)
        self.assertEqual(f(25, 0), 0)
        with self.assertRaises(ValueError):
            f(-1, 4)

    def test_boxes(self):
        f = load("03-operators/boxes.py").pack_items
        self.assertEqual(f(17, 5), (3, 2))
        self.assertEqual(f(0, 5), (0, 0))
        with self.assertRaises(ValueError):
            f(17, 0)

    def test_score(self):
        f = load("04-conditions/score.py").classify_score
        for value, label in [(0, "Practice needed"), (59, "Practice needed"),
                             (60, "Passed"), (89, "Passed"), (90, "Excellent"), (100, "Excellent")]:
            self.assertEqual(f(value), label)
        with self.assertRaises(ValueError):
            f(101)

    def test_loop(self):
        f = load("05-loops/sum_range.py").sum_to
        self.assertEqual(f(5), 15)
        self.assertEqual(f(0), 0)
        with self.assertRaises(ValueError):
            f(-1)

    def test_vowels(self):
        f = load("06-functions/vowels.py").count_vowels
        self.assertEqual(f("Hello"), 2)
        self.assertEqual(f("AEIOU"), 5)
        self.assertEqual(f(""), 0)

    def test_words(self):
        f = load("07-collections/word_counts.py").word_counts
        self.assertEqual(f("Python python code"), {"python": 2, "code": 1})
        self.assertEqual(f(""), {})

    def test_counter(self):
        C = load("08-oop/counter.py").Counter
        a, b = C(), C()
        a.increment()
        self.assertEqual((a.value, b.value), (1, 0))
        a.reset()
        self.assertEqual(a.value, 0)

    def test_gradebook(self):
        f = load("beginner-projects/gradebook.py").summarize_scores
        self.assertEqual(f([70, 80, 90]), {"average": 80, "minimum": 70, "maximum": 90})
        self.assertIsNone(f([]))
        with self.assertRaises(ValueError):
            f([101])

    def test_quiz(self):
        f = load("beginner-projects/quiz.py").score_quiz
        self.assertEqual(f(["B", "C", "A"], [" b ", "c", "D"]), 2)
        self.assertEqual(f([], []), 0)
        with self.assertRaises(ValueError):
            f(["B"], [])
if __name__ == "__main__":
    unittest.main()
