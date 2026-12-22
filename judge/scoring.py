"""Member D - Scoring, ranking and statistics (user stories D3, D4, D5, D6, D9)."""

VALID_VERDICTS = ("AC", "WA", "TLE", "RE", "CE")
STAFF_ROLES = ("admin", "judge")


# ---------------------------------------------------------------------------
# D3 - As a contestant, I want partial points for the tests my solution passes
#      so that a partly correct solution is still rewarded.
# ---------------------------------------------------------------------------
def calculate_submission_score(verdict, passed_tests, total_tests, max_points):
    """Return the points a single submission earns (rounded to 2 decimals)."""
    if verdict not in VALID_VERDICTS:                                 # B1
        raise ValueError("unknown verdict: " + str(verdict))
    if total_tests <= 0:                                              # B2
        raise ValueError("total_tests must be positive")
    if passed_tests < 0 or passed_tests > total_tests:                # B3
        raise ValueError("passed_tests must be between 0 and total_tests")
    if max_points <= 0:                                               # B4
        raise ValueError("max_points must be positive")
    if verdict == "CE":                                               # B5
        return 0.0
    if verdict == "AC":                                               # B6
        if passed_tests != total_tests:                               # B7
            raise ValueError("an AC verdict needs every test passed")
        return float(max_points)
    return round(max_points * passed_tests / total_tests, 2)
