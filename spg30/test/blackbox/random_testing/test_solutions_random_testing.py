"""BLACK-BOX TESTING - Random testing (fixed seeds) for growth, inputs and ranking.

Covers issues #35 - #43. Tool: Python unittest (run with coverage.py).
"""

import random
import unittest

from judge.analysis import GROWTH, estimate_growth, make_inputs
from judge.ranking import rank_solutions
from judge.submissions import compare_output


class TestRandom(unittest.TestCase):
    def test_exact_curves_are_recognised(self):
        rng = random.Random(35)
        for _ in range(200):
            name, function = rng.choice(GROWTH[1:6])
            first = rng.randint(8, 50)
            sizes = [first * 2 ** k for k in range(rng.randint(4, 7))]
            factor = rng.uniform(0.01, 100)
            self.assertEqual(estimate_growth(sizes, [factor * function(n) for n in sizes]), name)

    def test_quadratic_with_five_percent_noise(self):
        rng = random.Random(36)
        for _ in range(200):
            sizes = [500, 1000, 2000, 4000, 8000]
            values = [n * n * rng.uniform(0.95, 1.05) for n in sizes]
            self.assertEqual(estimate_growth(sizes, values), "O(n^2)")

    def test_list_inputs_hold_n_numbers_and_repeat(self):
        rng = random.Random(43)
        for _ in range(50):
            size = rng.randint(1, 300)
            (_, text), = make_inputs("list", [size])
            self.assertEqual(len(text.split()), size + 1)
            self.assertEqual(make_inputs("list", [size]), [(size, text)])

    def test_ranking_is_complete_and_never_holds_unverified_code(self):
        rng = random.Random(37)
        for _ in range(100):
            subs = {}
            for number in range(rng.randint(0, 12)):
                sid = "S%d" % number
                subs[sid] = {"id": sid, "team": "T", "problem_id": "P1",
                             "verdict": rng.choice(["AC", "WA"]),
                             "analysis": {"status": "OK", "largest_size": 4,
                                          "time_class": rng.choice(["O(1)", "O(n)", "O(n^2)"]),
                                          "space_class": "O(1)",
                                          "runs": [{"seconds": rng.random()}]}}
            state = {"problems": {"P1": {"requirements": {"max_time_class": "O(n)"}}},
                     "submissions": subs}
            rows = rank_solutions(state, "P1")
            self.assertEqual({r["id"] for r in rows},
                             {s["id"] for s in subs.values() if s["verdict"] == "AC"})
            self.assertEqual([r["rank"] for r in rows], list(range(1, len(rows) + 1)))
            met = [r["missed"] == "-" for r in rows]
            self.assertEqual(met, sorted(met, reverse=True))

    def test_spaces_never_change_the_comparison(self):
        rng = random.Random(39)
        for _ in range(200):
            words = [str(rng.randint(-99, 99)) for _ in range(rng.randint(1, 8))]
            spaced = "".join(rng.choice([" ", "\n", "  "]) + word for word in words)
            self.assertTrue(compare_output(spaced, " ".join(words)))


if __name__ == "__main__":
    unittest.main()
