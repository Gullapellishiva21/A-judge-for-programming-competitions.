VERDICTS = ("AC", "WA", "TLE", "RE", "CE")
ROLES = ("admin", "participant")
PENALTY = 20
SUBMISSION_KEYS = ("team", "problem", "minute", "verdict")


def _is_minute(value):
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def is_frozen(current_minute, freeze_minute):
    if not _is_minute(current_minute):
        return False, "Invalid current minute"
    if freeze_minute is None:
        return True, False
    if not _is_minute(freeze_minute):
        return False, "Invalid freeze minute"
    return True, current_minute >= freeze_minute


def build_scoreboard(submissions, current_minute, freeze_minute=None, role="participant"):
    if not isinstance(submissions, list):
        return False, "Invalid submissions"
    if role not in ROLES:
        return False, "Invalid role"
    ok, frozen = is_frozen(current_minute, freeze_minute)
    if not ok:
        return False, frozen
    for s in submissions:
        if not isinstance(s, dict) or not all(k in s for k in SUBMISSION_KEYS):
            return False, "Invalid submission"
        if not isinstance(s["team"], str) or not s["team"].strip():
            return False, "Invalid submission"
        if not isinstance(s["problem"], str) or not s["problem"].strip():
            return False, "Invalid submission"
        if not _is_minute(s["minute"]):
            return False, "Invalid submission"
        if s["verdict"] not in VERDICTS:
            return False, "Invalid verdict"

    hide_from = freeze_minute if frozen and role == "participant" else None
    teams = {}
    for s in sorted(submissions, key=lambda item: (item["minute"], item["verdict"] != "AC")):
        problems = teams.setdefault(s["team"], {})
        if hide_from is not None and s["minute"] >= hide_from:
            continue
        state = problems.setdefault(s["problem"], {"solved": False, "wrong": 0, "minute": 0})
        if state["solved"]:
            continue
        if s["verdict"] == "AC":
            state["solved"] = True
            state["minute"] = s["minute"]
        elif s["verdict"] != "CE":
            state["wrong"] += 1

    rows = []
    for team, problems in teams.items():
        solved = [p for p in problems.values() if p["solved"]]
        penalty = sum(p["minute"] + PENALTY * p["wrong"] for p in solved)
        rows.append({"team": team, "solved": len(solved), "penalty": penalty})
    rows.sort(key=lambda r: (-r["solved"], r["penalty"], r["team"]))
    return True, rows
