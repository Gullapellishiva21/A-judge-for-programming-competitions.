# Symbolic execution notes: filter_submissions() (Story 7)

Symbols: S = submissions, T = team filter, P = problem filter, V = verdict filter,
a = start_minute, b = end_minute, N = newest_first, W = the list of allowed verdicts.
For each entry s in S: s.team, s.problem, s.minute, s.verdict.

## Symbolic execution tree

```
filter_submissions(S, T, P, V, a, b, N)
 |
 S is not a list ?                                    -- True --> P1  "Invalid submissions"
 | False
 some s is not a dict or lacks a key ?                -- True --> P2  "Invalid submission"
 | False
 some s.team or s.problem is not a str ?              -- True --> P3  "Invalid submission"
 | False
 some s.minute is not a number or s.minute < 0 ?      -- True --> P4  "Invalid submission"
 | False
 some s.verdict not in W ?                            -- True --> P5  "Invalid submission"
 | False
 T or P is not None and (not a str or blank) ?        -- True --> P6  "Invalid filter"
 | False
 V is not None and V not in W ?                       -- True --> P7  "Invalid verdict"
 | False
 a or b is not None and (not a number or < 0) ?       -- True --> P8  "Invalid time range"
 | False
 a and b both given and a > b ?                       -- True --> P9  "Invalid time range"
 | False
 N is not a bool ?                                    -- True --> P10 "Invalid order"
 | False
 for each s: keep s unless one of the filters rejects it   (P11 to P17)
 sort by minute (ascending if N is False, descending if N is True)   (P18, P19)
 return (True, list)
```

## Paths, path conditions and solved inputs

| Path | Path condition | Solved input | Result |
|------|----------------|--------------|--------|
| P1 | S is not a list | S = 5 | (False, "Invalid submissions") |
| P2a | S is a list and some s is not a dict | S = [3] | (False, "Invalid submission") |
| P2b | all dicts and some s lacks a key | S = [{"id": 1}] | (False, "Invalid submission") |
| P3a | keys present and s.team is not a str | team = 7 | (False, "Invalid submission") |
| P3b | team is a str and s.problem is not a str | problem = 7 | (False, "Invalid submission") |
| P4a | strings fine and s.minute is not a number | minute = "7" | (False, "Invalid submission") |
| P4b | minute is a number and minute < 0 | minute = -7 | (False, "Invalid submission") |
| P5 | minute >= 0 and s.verdict not in W | verdict = "Nope" | (False, "Invalid submission") |
| P6a | S valid and T is not None and not a str | T = 1 | (False, "Invalid filter") |
| P6b | T is a str and T.strip() == "" | T = " " | (False, "Invalid filter") |
| P6c | T fine and P is not None and not a str | P = 1 | (False, "Invalid filter") |
| P6d | P is a str and P.strip() == "" | P = "" | (False, "Invalid filter") |
| P7 | filters fine and V is not None and V not in W | V = "Nope" | (False, "Invalid verdict") |
| P8a | V fine and a is not None and not a number | a = "1" | (False, "Invalid time range") |
| P8b | a is a number and a < 0 | a = -1 | (False, "Invalid time range") |
| P8c | a fine and b is not None and not a number | b = "1" | (False, "Invalid time range") |
| P8d | b is a number and b < 0 | b = -1 | (False, "Invalid time range") |
| P9 | a and b valid and a > b | a = 5, b = 4 | (False, "Invalid time range") |
| P10 | range fine and N is not a bool | N = "yes" | (False, "Invalid order") |
| P11 | all valid and S is empty | S = [] | (True, []) |
| P12 | T is not None and s.team.lower() != T.strip().lower() | T = "blue", team "red" | entry removed |
| P13 | P is not None and s.problem.lower() != P.strip().lower() | P = "B", problem "A" | entry removed |
| P14 | V is not None and s.verdict != V | V = "Runtime Error", verdict "Accepted" | entry removed |
| P15 | a is not None and s.minute < a | minute 5, a = 6 | entry removed |
| P16 | b is not None and s.minute > b | minute 5, b = 4 | entry removed |
| P17 | every filter accepts s | team red, problem A, Accepted, minute 5, a = b = 5 | entry kept |
| P18 | N is False | minutes 9 and 2 | ids in order 2, 1 |
| P19 | N is True | minutes 9 and 2 | ids in order 1, 2 |

All 27 paths are feasible. The loops over S do not multiply the paths: each loop
decides one condition for the whole list.

## Concolic testing (run order)

1. Run 1, concrete input (S = [red at 4, blue at 8], T = "red"): path P17 for the first entry and P12 for the second. Recorded conditions: S is a list, entries valid, T valid, team differs for the second entry.
2. Negate "team differs" for the second entry: T = "blue", so the first entry is removed (P12) and the second is kept.
3. Negate "minute >= a" while keeping T = "red": a = 5, the first entry is removed (P15).
4. Negate "a <= b": a = 5, b = 4 gives path P9.
5. Negate "N is a bool": N = "yes" gives path P10.
6. Negate "S is a list": S = 5 gives path P1.

The matching tests are the `test_P*` and `test_concolic_run_*` tests in
`test_history_symbolic_execution.py`.
