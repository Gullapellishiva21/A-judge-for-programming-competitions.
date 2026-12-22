"""Ranking verified solutions (#37) and comparing a team with the others (#42)."""

from judge import JudgeError
from judge.analysis import class_index, make_inputs, measure_scalability

STAFF_ROLES = ("admin", "judge")


def growth_level(name):
    """Level used to compare solutions. Measurements cannot reliably separate O(n)
    from O(n log n), so both count as the same level."""
    return class_index("O(n)" if name == "O(n log n)" else name)


def missed_requirements(report, requirements):
    """List what a measured solution misses. An empty list means it meets everything."""
    missed = []
    if report["status"] != "OK":
        missed.append("stopped with %s after size %d" % (report["status"], report["largest_size"]))
    for key, label in (("time_class", "time"), ("space_class", "space")):
        limit = requirements.get("max_" + key)
        if limit is None:
            continue
        if report[key] is None:
            missed.append("%s could not be measured" % label)
        elif growth_level(report[key]) > growth_level(limit):
            missed.append("%s is %s, allowed %s" % (label, report[key], limit))
    return missed


def analyse_submission(state, requester, submission_id):
    """Measure an accepted submission and store the report on it."""
    user = state["users"].get(requester)
    if user is None or user["role"] not in STAFF_ROLES:
        raise JudgeError("only judges and admins can analyse submissions")
    submission = state["submissions"].get(submission_id)
    if submission is None:
        raise JudgeError("unknown submission: " + str(submission_id))
    if submission["verdict"] != "AC":
        raise JudgeError("only accepted (AC) submissions are analysed")
    requirements = state["problems"][submission["problem_id"]].get("requirements")
    if requirements is None:
        raise JudgeError("set the requirements of this problem first")
    inputs = make_inputs(requirements["input_kind"], requirements["sizes"])
    report = measure_scalability(submission["source"], inputs)
    submission["analysis"] = report
    return report


def rank_solutions(state, problem_id):
    """Rank analysed AC submissions: requirements met, time, space, then seconds."""
    problem = state["problems"].get(problem_id)
    if problem is None:
        raise JudgeError("unknown problem: " + str(problem_id))
    requirements = problem.get("requirements") or {}
    worst = 99
    rows = []
    for submission in state["submissions"].values():
        if submission["problem_id"] != problem_id or submission["verdict"] != "AC":
            continue                      # code that is not verified is never ranked
        report = submission.get("analysis")
        if report is None:
            continue
        missed = missed_requirements(report, requirements)
        time_rank = growth_level(report["time_class"]) if report["time_class"] else worst
        space_rank = growth_level(report["space_class"]) if report["space_class"] else worst
        seconds = report["runs"][-1]["seconds"] if report["runs"] else 0.0
        rows.append(((len(missed), time_rank, space_rank, seconds, submission["id"]),
                     {"id": submission["id"], "team": submission["team"],
                      "time": report["time_class"], "space": report["space_class"],
                      "seconds": seconds, "missed": "; ".join(missed) or "-"}))
    rows.sort(key=lambda row: row[0])
    return [dict(row, rank=position) for position, (_, row) in enumerate(rows, start=1)]


def compare_with_others(rows, team):
    """Describe where ``team`` stands on a ranked scoreboard."""
    own = next((row for row in rows if row["team"] == team), None)
    if own is None:
        raise JudgeError("your team is not on this scoreboard")
    leader = rows[0]
    return {"rank": own["rank"], "teams": len(rows),
            "ahead": [row["team"] for row in rows if row["rank"] < own["rank"]],
            "behind": [row["team"] for row in rows if row["rank"] > own["rank"]],
            "solved_gap": leader["solved"] - own["solved"],
            "points_gap": round(max(r["points"] for r in rows) - own["points"], 2)}
