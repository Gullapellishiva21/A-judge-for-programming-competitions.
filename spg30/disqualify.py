"""Story 18: disqualify a participant (team) and recompute the rankings."""

from sm1471.scoreboard import build_scoreboard

MAX_REASON_LENGTH = 200


def _is_text(value):
    return isinstance(value, str) and value.strip() != ""


def disqualify(disqualified, submissions, team, reason, role):
    """Return (True, new dict of team -> reason) or (False, message)."""
    if role != "admin":
        return False, "Only an admin can disqualify"
    if not isinstance(disqualified, dict):
        return False, "Invalid disqualified list"
    if not isinstance(submissions, list):
        return False, "Invalid submissions"
    if not _is_text(team):
        return False, "Invalid team"
    if not _is_text(reason) or len(reason.strip()) > MAX_REASON_LENGTH:
        return False, "Invalid reason"
    if team in disqualified:
        return False, "Already disqualified"
    if not any(isinstance(s, dict) and s.get("team") == team for s in submissions):
        return False, "Team not found"
    updated = dict(disqualified)
    updated[team] = reason.strip()
    return True, updated


def recompute_rankings(submissions, disqualified, current_minute, freeze_minute=None,
                       role="participant"):
    """Rank the remaining teams. Disqualified teams are listed last without a rank."""
    if not isinstance(disqualified, dict):
        return False, "Invalid disqualified list"
    ok, rows = build_scoreboard(submissions, current_minute, freeze_minute, role)
    if not ok:
        return False, rows
    ranked, removed = [], []
    previous, rank = None, 0
    for row in rows:
        if row["team"] in disqualified:
            removed.append(dict(row, rank=None, status="disqualified"))
            continue
        key = (row["solved"], row["penalty"])
        if key != previous:
            rank = len(ranked) + 1
            previous = key
        ranked.append(dict(row, rank=rank, status="active"))
    return True, ranked + removed
