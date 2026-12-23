# Black-box testing, technique: random testing
# Tool: unittest (coverage.py for coverage). Function under test: export_results_report in exportfinalresult.py
# Each test states its input and expected result; run to see the actual result.

import json
import random
import unittest
from mak80.exportfinalresult import export_results_report, _rank_rows, _is_number


def row(team="red", solved=3, penalty=120):
    return {"team": team, "solved": solved, "penalty": penalty}


def ok(*args, **kwargs):
    result = export_results_report(*args, **kwargs)
    assert result[0] is True, result
    return result[1]


BAD = (False, "Invalid standings")


def random_standings(rng, count):
    names = ["red", "blue", "green", "gold", "pink", "teal", "navy", "lime", "plum", "rust"]
    rng.shuffle(names)
    return [row(names[i], rng.randint(0, 6), rng.choice([0, 20, 40, 60, 80, 100, 150])) for i in range(count)]


class TestRandom(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(7095)

    def test_json_row_count_matches(self):
        for _ in range(200):
            s = random_standings(self.rng, self.rng.randint(0, 10))
            self.assertEqual(len(json.loads(ok(s, "F", "json"))["results"]), len(s))

    def test_csv_line_count(self):
        for _ in range(200):
            s = random_standings(self.rng, self.rng.randint(0, 10))
            self.assertEqual(len(ok(s, "F", "csv").split("\n")), len(s) + 1)

    def test_text_line_count(self):
        for _ in range(200):
            s = random_standings(self.rng, self.rng.randint(1, 10))
            self.assertEqual(len(ok(s, "F").split("\n")), len(s) + 1)

    def test_sorted_by_solved_then_penalty(self):
        for _ in range(200):
            rows = json.loads(ok(random_standings(self.rng, self.rng.randint(0, 10)), "F", "json"))["results"]
            keys = [(-r["solved"], r["penalty"]) for r in rows]
            self.assertEqual(keys, sorted(keys))

    def test_order_of_input_does_not_matter(self):
        for _ in range(200):
            s = random_standings(self.rng, self.rng.randint(0, 10))
            shuffled = list(s)
            self.rng.shuffle(shuffled)
            self.assertEqual(ok(s, "F", "json"), ok(shuffled, "F", "json"))

    def test_rank_rules(self):
        for _ in range(200):
            rows = json.loads(ok(random_standings(self.rng, self.rng.randint(1, 10)), "F", "json"))["results"]
            self.assertEqual(rows[0]["rank"], 1)
            for i in range(1, len(rows)):
                same = (rows[i]["solved"], rows[i]["penalty"]) == (rows[i - 1]["solved"], rows[i - 1]["penalty"])
                self.assertEqual(rows[i]["rank"], rows[i - 1]["rank"] if same else i + 1)

    def test_all_teams_present(self):
        for _ in range(200):
            s = random_standings(self.rng, self.rng.randint(0, 10))
            rows = json.loads(ok(s, "F", "json"))["results"]
            self.assertEqual(sorted(r["team"] for r in rows), sorted(r["team"] for r in s))

    def test_input_never_changed(self):
        for _ in range(100):
            s = random_standings(self.rng, self.rng.randint(0, 10))
            copy = [dict(r) for r in s]
            ok(s, "F", "json")
            self.assertEqual(s, copy)

    def test_random_invalid_row_rejected(self):
        for _ in range(200):
            s = random_standings(self.rng, self.rng.randint(1, 8))
            target = self.rng.choice(s)
            self.rng.choice([
                lambda r: r.pop("team"), lambda r: r.update(team=""), lambda r: r.update(solved=-1),
                lambda r: r.update(solved="1"), lambda r: r.update(penalty=-1), lambda r: r.update(penalty=None),
            ])(target)
            self.assertEqual(export_results_report(s, "F"), BAD)

    def test_random_bad_format_rejected(self):
        for value in (None, 0, "xml", "Text", "", ["text"]):
            self.assertEqual(export_results_report([row()], "F", value), (False, "Invalid format"))


    def test_random_bad_name_rejected(self):
        for value in (None, 0, "", "  ", ["F"]):
            self.assertEqual(export_results_report([row()], value), (False, "Invalid contest name"))

    def test_random_non_list_standings_rejected(self):
        for value in (None, 0, "x", {"team": "a"}, (row(),)):
            self.assertEqual(export_results_report(value, "F"), BAD)

    def test_random_duplicate_rejected(self):
        for _ in range(100):
            s = random_standings(self.rng, self.rng.randint(2, 8))
            s.append(dict(self.rng.choice(s)))
            self.assertEqual(export_results_report(s, "F"), (False, "Duplicate team"))

    def test_random_empty_text(self):
        for name in ("A", "B", "Cup"):
            self.assertIn("No teams", ok([], name))


if __name__ == "__main__":
    unittest.main()
