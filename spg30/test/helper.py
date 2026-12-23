"""Shared set-up: a running contest with one problem and one registered team."""

from datetime import datetime, timedelta

from judge import contests, submissions
from judge.storage import empty_state

CREATED = datetime(2026, 12, 20, 9, 0)
NOW = datetime(2026, 12, 20, 10, 5)          # five minutes after the start
FAST = "n = int(input())\nprint(n * (n - 1) // 2)\n"


def make_contest():
    state = empty_state()
    state["users"] = {"admin": {"role": "admin", "team": None},
                      "judge": {"role": "judge", "team": None},
                      "alice": {"role": "contestant", "team": "Alpha"}}
    state["teams"]["Alpha"] = {"captain": "alice", "members": ["alice"]}
    cid = contests.create_contest(state, "admin", "Winter Cup", "2026-12-20 10:00", 180, 0, CREATED)
    pid = contests.add_problem(state, "admin", cid, "Count Pairs", "", 100, 2, CREATED)
    contests.add_test_case(state, "admin", pid, "4\n", "6\n", True)
    contests.add_test_case(state, "admin", pid, "10\n", "45\n", False)
    contests.register_team_for_contest(state, "alice", cid, "Alpha", CREATED)
    return state, cid, pid


def submit(case, source, seconds=0):
    """Submit as alice and return the judged submission."""
    sid = submissions.submit_solution(case.state, "alice", case.cid, case.pid, "python", source,
                                      NOW + timedelta(seconds=seconds))
    return case.state["submissions"][sid]
