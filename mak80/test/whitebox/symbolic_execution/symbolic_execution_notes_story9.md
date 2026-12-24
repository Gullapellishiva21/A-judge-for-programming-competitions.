# Symbolic execution and concolic notes, Story 9 (save and load contest state)

Symbolic inputs: state = S (a dict with name, teams, problems, submissions), path = P.

## _check_state paths
| Path | Path condition | Result |
|---|---|---|
| C1 | S is not a dict | False |
| C2 | S is a dict AND a required key is missing | False |
| C3 | all keys present AND name is not a non-blank str | False |
| C4 | as C3 AND teams is not a list, or one team is not a non-blank str | False |
| C5 | as C4 AND problems is not a list, or one problem is not a non-blank str | False |
| C6 | as C5 AND submissions is not a list, or one item is not a dict | False |
| C7 | all conditions valid | True |

## save_contest_state paths
| Path | Path condition | Result |
|---|---|---|
| S1 | P is not a non-blank str | (False, "Invalid path") |
| S2 | P is text AND P.strip().lower() does not end with .json | (False, "Invalid path") |
| S3 | P valid AND _check_state(S) is False | (False, "Invalid state") |
| S4 | P and S valid AND the write raises OSError, TypeError or ValueError | (False, "Cannot write file") |
| S5 | P and S valid AND the write works | (True, P.strip()) |

## load_contest_state paths
| Path | Path condition | Result |
|---|---|---|
| L1 | P is not a non-blank str | (False, "Invalid path") |
| L2 | P is text AND does not end with .json | (False, "Invalid path") |
| L3 | P valid AND the file does not exist | (False, "File not found") |
| L4 | file exists AND its text is not valid JSON | (False, "Invalid JSON") |
| L5 | file cannot be read (for example P is a folder) | (False, "Cannot read file") |
| L6 | JSON loads AND _check_state is False | (False, "Invalid state") |
| L7 | JSON loads AND _check_state is True | (True, state) |

## Concolic runs
1. Path "state.json" passes the extension condition. Negate it with "state.txt" to reach S2.
2. A full state passes _check_state. Negate it by deleting the teams key to reach S3.
3. An existing file reaches L7. Negate the exists condition by deleting the file to reach L3.
4. A valid file reaches L7. Negate the JSON condition by appending "}" to reach L4.

Rewrite this in your own words and draw the symbolic execution tree for the report.
