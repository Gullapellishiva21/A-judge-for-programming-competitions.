VERDICTS = (
    "Accepted",
    "Wrong Answer",
    "Time Limit Exceeded",
    "Runtime Error",
    "Compile Error",
    "Presentation Error",
)
REQUIRED_KEYS = ("id", "team", "problem", "minute", "verdict")


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def filter_submissions(submissions, team=None, problem=None, verdict=None,
                       start_minute=None, end_minute=None, newest_first=False):
    if not isinstance(submissions, list):
        return False, "Invalid submissions"

    for s in submissions:
        if not isinstance(s, dict) or not all(key in s for key in REQUIRED_KEYS):
            return False, "Invalid submission"
        if not isinstance(s["team"], str) or not isinstance(s["problem"], str):
            return False, "Invalid submission"
        if not _is_number(s["minute"]) or s["minute"] < 0:
            return False, "Invalid submission"
        if s["verdict"] not in VERDICTS:
            return False, "Invalid submission"

    for value in (team, problem):
        if value is not None and (not isinstance(value, str) or not value.strip()):
            return False, "Invalid filter"

    if verdict is not None and verdict not in VERDICTS:
        return False, "Invalid verdict"

    for value in (start_minute, end_minute):
        if value is not None and (not _is_number(value) or value < 0):
            return False, "Invalid time range"
    if start_minute is not None and end_minute is not None and start_minute > end_minute:
        return False, "Invalid time range"

    if not isinstance(newest_first, bool):
        return False, "Invalid order"

    result = []
    for s in submissions:
        if team is not None and s["team"].lower() != team.strip().lower():
            continue
        if problem is not None and s["problem"].lower() != problem.strip().lower():
            continue
        if verdict is not None and s["verdict"] != verdict:
            continue
        if start_minute is not None and s["minute"] < start_minute:
            continue
        if end_minute is not None and s["minute"] > end_minute:
            continue
        result.append(dict(s))

    result.sort(key=lambda x: x["minute"], reverse=newest_first)
    return True, result
