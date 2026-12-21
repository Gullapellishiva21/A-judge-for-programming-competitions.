REQUIRED_KEYS = ("id", "team", "problem", "minute", "verdict")
ACCEPTED = "AC"


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _rate(accepted, total):
    if total == 0:
        return 0.0
    return round(accepted * 100 / total, 2)


def get_contest_analytics(submissions):
    if not isinstance(submissions, list):
        return False, "Invalid submissions"

    for s in submissions:
        if not isinstance(s, dict) or not all(key in s for key in REQUIRED_KEYS):
            return False, "Invalid submission"
        if not isinstance(s["team"], str) or not s["team"].strip():
            return False, "Invalid submission"
        if not isinstance(s["problem"], str) or not s["problem"].strip():
            return False, "Invalid submission"
        if not _is_number(s["minute"]) or s["minute"] < 0:
            return False, "Invalid submission"
        if not isinstance(s["verdict"], str) or not s["verdict"].strip():
            return False, "Invalid submission"

    problems = {}
    verdicts = {}
    teams = set()
    accepted_total = 0

    for s in submissions:
        teams.add(s["team"])
        verdicts[s["verdict"]] = verdicts.get(s["verdict"], 0) + 1
        info = problems.setdefault(
            s["problem"],
            {"submissions": 0, "accepted": 0, "first_solve_minute": None, "teams_solved": set()},
        )
        info["submissions"] += 1
        if s["verdict"] == ACCEPTED:
            accepted_total += 1
            info["accepted"] += 1
            info["teams_solved"].add(s["team"])
            if info["first_solve_minute"] is None or s["minute"] < info["first_solve_minute"]:
                info["first_solve_minute"] = s["minute"]

    per_problem = {}
    for name in sorted(problems):
        info = problems[name]
        per_problem[name] = {
            "submissions": info["submissions"],
            "accepted": info["accepted"],
            "acceptance_rate": _rate(info["accepted"], info["submissions"]),
            "first_solve_minute": info["first_solve_minute"],
            "teams_solved": len(info["teams_solved"]),
        }

    easiest = None
    hardest = None
    if per_problem:
        ordered = sorted(per_problem, key=lambda p: (-per_problem[p]["acceptance_rate"], p))
        easiest = ordered[0]
        hardest = sorted(per_problem, key=lambda p: (per_problem[p]["acceptance_rate"], p))[0]

    return True, {
        "total_submissions": len(submissions),
        "accepted_submissions": accepted_total,
        "acceptance_rate": _rate(accepted_total, len(submissions)),
        "teams": len(teams),
        "verdicts": dict(sorted(verdicts.items())),
        "problems": per_problem,
        "easiest_problem": easiest,
        "hardest_problem": hardest,
    }
