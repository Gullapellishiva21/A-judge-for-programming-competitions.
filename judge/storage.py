"""Member D - Storage and persistence (user stories D1, D2, D7, D8).

The whole system state is a plain dictionary, so it can be serialised to a
JSON text file (the brief says: no database, use a serialised text file).
"""

import json
import os

FORMAT_VERSION = 1
REQUIRED_KEYS = ("users", "teams", "contests", "problems", "submissions")


class StorageError(Exception):
    """Raised when a data file cannot be read or written safely."""


def empty_state():
    """Return a new, empty system state with every required section."""
    return {key: {} for key in REQUIRED_KEYS}


# ---------------------------------------------------------------------------
# D1 - As an admin, I want the system state saved to a text file
#      so that no data is lost when the program closes.
# ---------------------------------------------------------------------------
def save_state(state, file_path):
    """Save ``state`` to ``file_path`` as JSON and return the characters written.

    The file is written to a temporary file first and then renamed, so a crash
    half-way through never leaves a half-written data file behind.
    """
    if not isinstance(state, dict):                                   # B1
        raise TypeError("state must be a dictionary")
    if not isinstance(file_path, str) or not file_path.endswith(".json"):  # B2
        raise ValueError("file_path must be a .json file name")
    missing = [key for key in REQUIRED_KEYS if key not in state]
    if missing:                                                       # B3
        raise ValueError("state is missing sections: " + ", ".join(missing))
    directory = os.path.dirname(file_path)
    if directory and not os.path.isdir(directory):                    # B4
        os.makedirs(directory)
    payload = {"version": FORMAT_VERSION, "data": state}
    text = json.dumps(payload, indent=2, sort_keys=True)
    temp_path = file_path + ".tmp"
    with open(temp_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.replace(temp_path, file_path)
    return len(text)


# ---------------------------------------------------------------------------
# D2 - As an admin, I want the saved state loaded and checked at start-up
#      so that the system continues where it stopped and rejects corrupt data.
# ---------------------------------------------------------------------------
def load_state(file_path):
    """Load and validate the state saved by :func:`save_state`.

    * missing or empty file  -> a new empty state
    * invalid JSON           -> StorageError
    * wrong structure        -> StorageError
    * wrong format version   -> StorageError
    * missing sections       -> repaired with empty sections
    """
    if not os.path.exists(file_path):                                 # B1
        return empty_state()
    with open(file_path, "r", encoding="utf-8") as handle:
        text = handle.read()
    if text.strip() == "":                                            # B2
        return empty_state()
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as error:                             # B3
        raise StorageError("data file is corrupted: " + str(error))
    if not isinstance(payload, dict) or not isinstance(payload.get("data"), dict):  # B4
        raise StorageError("data file has an invalid structure")
    if payload.get("version") != FORMAT_VERSION:                      # B5
        raise StorageError("unsupported data file version: " + str(payload.get("version")))
    data = payload["data"]
    for key in REQUIRED_KEYS:                                         # B6 (loop)
        if key not in data:                                           # B7
            data[key] = {}
    return data
