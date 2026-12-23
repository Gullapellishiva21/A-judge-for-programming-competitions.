import json

REQUIRED_KEYS = ("name", "teams", "problems", "submissions")


def _is_text(value):
    return isinstance(value, str) and value.strip() != ""


def _check_state(state):
    if not isinstance(state, dict):
        return False

    if not all(key in state for key in REQUIRED_KEYS):
        return False

    if not _is_text(state["name"]):
        return False

    if not isinstance(state["teams"], list) or not all(_is_text(team) for team in state["teams"]):
        return False

    if not isinstance(state["problems"], list) or not all(_is_text(problem) for problem in state["problems"]):
        return False

    if not isinstance(state["submissions"], list) or not all(isinstance(item, dict) for item in state["submissions"]):
        return False

    return True


def save_contest_state(state, path):
    if not _is_text(path) or not path.strip().lower().endswith(".json"):
        return False, "Invalid path"

    if not _check_state(state):
        return False, "Invalid state"

    try:
        with open(path.strip(), "w", encoding="utf-8") as handle:
            json.dump(state, handle, indent=2)
    except (OSError, TypeError, ValueError):
        return False, "Cannot write file"

    return True, path.strip()


def load_contest_state(path):
    if not _is_text(path) or not path.strip().lower().endswith(".json"):
        return False, "Invalid path"

    try:
        with open(path.strip(), "r", encoding="utf-8") as handle:
            state = json.load(handle)
    except FileNotFoundError:
        return False, "File not found"
    except json.JSONDecodeError:
        return False, "Invalid JSON"
    except OSError:
        return False, "Cannot read file"

    if not _check_state(state):
        return False, "Invalid state"

    return True, state