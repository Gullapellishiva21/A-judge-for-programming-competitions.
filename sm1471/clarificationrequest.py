STATUSES = ("open", "answered")
MAX_QUESTION_LENGTH = 500


def _is_text(value):
    return isinstance(value, str) and value.strip() != ""


def _is_minute(value):
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0


def submit_clarification(requests, team, problem, question, minute):
    if not isinstance(requests, list):
        return False, "Invalid requests"

    if not _is_text(team):
        return False, "Invalid team"

    if not _is_text(problem):
        return False, "Invalid problem"

    if not _is_text(question):
        return False, "Invalid question"

    if len(question.strip()) > MAX_QUESTION_LENGTH:
        return False, "Question too long"

    if not _is_minute(minute):
        return False, "Invalid minute"

    entry = {
        "id": len(requests) + 1,
        "team": team.strip(),
        "problem": problem.strip(),
        "question": question.strip(),
        "minute": minute,
        "status": "open",
        "answer": None,
        "judge": None,
        "answer_minute": None,
    }
    return True, requests + [entry]


def answer_clarification(requests, request_id, answer, judge, minute):
    if not isinstance(requests, list):
        return False, "Invalid requests"

    if not isinstance(request_id, int) or isinstance(request_id, bool):
        return False, "Invalid request id"

    if not _is_text(answer):
        return False, "Invalid answer"

    if not _is_text(judge):
        return False, "Invalid judge"

    if not _is_minute(minute):
        return False, "Invalid minute"

    updated = []
    found = False
    for entry in requests:
        if entry["id"] != request_id:
            updated.append(entry)
            continue

        found = True
        if entry["status"] == "answered":
            return False, "Already answered"

        if minute < entry["minute"]:
            return False, "Answer before question"

        changed = dict(entry)
        changed["status"] = "answered"
        changed["answer"] = answer.strip()
        changed["judge"] = judge.strip()
        changed["answer_minute"] = minute
        updated.append(changed)

    if not found:
        return False, "Request not found"

    return True, updated


def list_clarifications(requests, status=None, team=None, problem=None):
    if not isinstance(requests, list):
        return False, "Invalid requests"

    if status is not None and status not in STATUSES:
        return False, "Invalid status"

    result = []
    for entry in requests:
        if status is not None and entry["status"] != status:
            continue
        if team is not None and entry["team"] != team:
            continue
        if problem is not None and entry["problem"] != problem:
            continue
        result.append(entry)

    return True, result