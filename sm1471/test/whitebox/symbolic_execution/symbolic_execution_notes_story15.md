# Symbolic execution notes: scoreboard freeze and unfreeze (Story 15)

Functions: `is_frozen(current_minute, freeze_minute)` and `build_scoreboard(submissions, current_minute, freeze_minute, role)` in `sm1471/scoreboard.py`.

Symbols: T = current_minute, Z = freeze_minute, S = submissions, R = role. For one submission s: s.team, s.problem, s.minute (m), s.verdict (v).

## 1. `is_frozen(T, Z)`

```
is_frozen(T, Z)
 |
 T is not a non-negative int ?        -- True --> F1  (False, "Invalid current minute")
 | False
 Z is None ?                          -- True --> F2  (True, False)
 | False
 Z is not a non-negative int ?        -- True --> F3  (False, "Invalid freeze minute")
 | False
 T >= Z ?                             -- True --> F4  (True, True)
                                      -- False -> F5  (True, False)
```

| Path | Path condition | Solved input | Result |
|------|----------------|--------------|--------|
| F1 | T is not a non-negative int | T = -3 | (False, "Invalid current minute") |
| F2 | T valid and Z = None | T = 4, Z = None | (True, False) |
| F3 | T valid, Z not None and Z not a valid minute | Z = "9" | (False, "Invalid freeze minute") |
| F4 | T and Z valid and T >= Z | T = 9, Z = 9 | (True, True) |
| F5 | T and Z valid and T < Z | T = 8, Z = 9 | (True, False) |

## 2. `build_scoreboard(S, T, Z, R)`: validation paths

| Path | Path condition | Solved input | Result |
|------|----------------|--------------|--------|
| S1 | S is not a list | S = () | (False, "Invalid submissions") |
| S2 | S is a list and R not in ("admin", "participant") | R = "guest" | (False, "Invalid role") |
| S3 | S, R valid and is_frozen(T, Z) fails | T = -1 (or Z = 2.5) | the is_frozen message |
| S4 | all above valid and some s is not a dict or lacks a key | S = ["x"] | (False, "Invalid submission") |
| S5 | some s.team is not a str or is blank | team = " " | (False, "Invalid submission") |
| S6 | some s.problem is not a str or is blank | problem = 3 | (False, "Invalid submission") |
| S7 | some s.minute is not a non-negative int | minute = True | (False, "Invalid submission") |
| S8 | some s.verdict not in (AC, WA, TLE, RE, CE) | verdict = "PASS" | (False, "Invalid verdict") |
| S9 | everything valid and S is empty | S = [] | (True, []) |

## 3. `build_scoreboard`: processing paths

Frozen = (Z is not None and T >= Z). Hide-from H = Z when Frozen and R = "participant", otherwise None. Submissions are sorted by (minute, verdict is not AC).

| Path | Path condition | Solved input | Result |
|------|----------------|--------------|--------|
| P1 | H is not None and m >= H | m = 80, T = 90, Z = 60 | team listed with 0 solved |
| P2 | not hidden and the problem is already solved | AC at 5, then RE at 6 | the second submission is ignored |
| P3 | not hidden, not solved yet and v = AC | AC at 15 | 1 solved, penalty 15 |
| P4 | not hidden, not solved yet, v is not AC and v is not CE | TLE at 5, AC at 15 | penalty 15 + 20 = 35 |
| P5 | not hidden, not solved yet and v = CE | CE at 5, AC at 15 | penalty 15 (CE not counted) |
| P6 | rows sorted by (-solved, penalty, team) | five teams | order d, b, c, a |
| P7 | R = "admin" | R = "admin" | never frozen for admin |
| P8 | T < Z | T = 50, Z = 60 | not frozen, everything shown |
| P9 | same minute, AC and WA | WA at 7, AC at 7 | AC is processed first, so the WA is ignored |

## 4. Concolic runs

Start with a concrete input, record the path condition, negate one condition, solve it for the next input.

| Run | Concrete input | Path condition recorded | Result |
|-----|----------------|-------------------------|--------|
| 1 | WA at 30, AC at 40, T = 100, Z = 50, participant | Frozen, both m < Z, WA is a counted wrong, AC solves | 1 solved, penalty 60 |
| 2 | negate "m < Z" for the AC: solve m = 50 | Frozen, m >= Z for the AC | AC hidden, 0 solved |
| 3 | negate "R = participant": R = admin | not hidden | 1 solved, penalty 70 |
| 4 | negate "Frozen": T = 49 | T < Z | 1 solved, penalty 70 |
| 5 | negate "v is not CE": WA becomes CE | v = CE | 1 solved, penalty 40 |
| 6 | negate "not solved yet": AC first, then WA | state solved is True for the WA | 1 solved, penalty 30 |

A bug was found with the same-minute path P9: when a wrong and a correct submission had the same minute, the result depended on the order of the input. The sort key now puts the correct one first.
