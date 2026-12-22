import json

FORMATS = ("text", "csv", "json")


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _rank_rows(standings):
    ordered = sorted(standings, key=lambda r: (-r["solved"], r["penalty"], r["team"].lower()))
    rows = []
    for index, row in enumerate(ordered):
        if index > 0 and row["solved"] == ordered[index - 1]["solved"] and row["penalty"] == ordered[index - 1]["penalty"]:
            rank = rows[-1]["rank"]
        else:
            rank = index + 1
        rows.append({"rank": rank, "team": row["team"], "solved": row["solved"], "penalty": row["penalty"]})
    return rows


def export_results_report(standings, contest_name, report_format="text"):
    if not isinstance(contest_name, str) or not contest_name.strip():
        return False, "Invalid contest name"

    if report_format not in FORMATS:
        return False, "Invalid format"

    if not isinstance(standings, list):
        return False, "Invalid standings"

    names = set()
    for row in standings:
        if not isinstance(row, dict) or not all(key in row for key in ("team", "solved", "penalty")):
            return False, "Invalid standings"
        if not isinstance(row["team"], str) or not row["team"].strip():
            return False, "Invalid standings"
        if isinstance(row["solved"], bool) or not isinstance(row["solved"], int) or row["solved"] < 0:
            return False, "Invalid standings"
        if not _is_number(row["penalty"]) or row["penalty"] < 0:
            return False, "Invalid standings"
        key = row["team"].strip().lower()
        if key in names:
            return False, "Duplicate team"
        names.add(key)

    rows = _rank_rows(standings)
    title = contest_name.strip()

    if report_format == "json":
        return True, json.dumps({"contest": title, "results": rows}, indent=2)

    if report_format == "csv":
        lines = ["rank,team,solved,penalty"]
        for row in rows:
            lines.append("%d,%s,%d,%s" % (row["rank"], row["team"], row["solved"], row["penalty"]))
        return True, "\n".join(lines)

    lines = ["Final results: " + title]
    if not rows:
        lines.append("No teams")
    for row in rows:
        lines.append("%d. %s - solved %d, penalty %s" % (row["rank"], row["team"], row["solved"], row["penalty"]))
    return True, "\n".join(lines)