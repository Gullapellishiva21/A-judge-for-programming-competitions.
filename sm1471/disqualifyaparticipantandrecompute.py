MAX_REASON_LENGTH = 200


def _is_text(value):
    return isinstance(value, str) and value.strip() != ""


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value >= 0


def _check_standings(standings):
    if not isinstance(standings, list):
        return "Invalid standings"

    seen = set()
    for row in standings:
        if not isinstance(row, dict) or not all(key in row for key in ("team", "solved", "penalty")):
            return "Invalid standings"

        if not _is_text(row["team"]):
            return "Invalid standings"

        if not isinstance(row["solved"], int) or isinstance(row["solved"], bool) or row["solved"] < 0:
            return "Invalid standings"

        if not _is_number(row["penalty"]):
            return "Invalid standings"

        name = row["team"].strip().lower()
        if name in seen:
            return "Duplicate team"
        seen.add(name)

    return None


def _check_disqualified(disqualified):
    if not isinstance(disqualified, list):
        return False

    for item in disqualified:
        if not isinstance(item, dict) or not _is_text(item.get("team")) or not _is_text(item.get("reason")):
            return False

    return True


def recompute_rankings(standings, disqualified):
    error = _check_standings(standings)
    if error:
        return False, error

    if not _check_disqualified(disqualified):
        return False, "Invalid disqualified list"

    removed = {item["team"].strip().lower() for item in disqualified}
    rows = [row for row in standings if row["team"].strip().lower() not in removed]
    rows.sort(key=lambda row: (-row["solved"], row["penalty"], row["team"].strip().lower()))

    rankings = []
    for index, row in enumerate(rows):
        rank = index + 1
        if index > 0 and row["solved"] == rows[index - 1]["solved"] and row["penalty"] == rows[index - 1]["penalty"]:
            rank = rankings[index - 1]["rank"]
        rankings.append({"rank": rank, "team": row["team"].strip(), "solved": row["solved"], "penalty": row["penalty"]})

    return True, rankings


def disqualify_participant(standings, disqualified, team, reason):
    error = _check_standings(standings)
    if error:
        return False, error

    if not _check_disqualified(disqualified):
        return False, "Invalid disqualified list"

    if not _is_text(team):
        return False, "Invalid team"

    if not _is_text(reason):
        return False, "Invalid reason"

    if len(reason.strip()) > MAX_REASON_LENGTH:
        return False, "Reason too long"

    name = team.strip().lower()
    match = [row for row in standings if row["team"].strip().lower() == name]
    if not match:
        return False, "Team not found"

    if any(item["team"].strip().lower() == name for item in disqualified):
        return False, "Already disqualified"

    updated = disqualified + [{"team": match[0]["team"].strip(), "reason": reason.strip()}]
    ranked = recompute_rankings(standings, updated)
    return True, {"disqualified": updated, "rankings": ranked[1]}