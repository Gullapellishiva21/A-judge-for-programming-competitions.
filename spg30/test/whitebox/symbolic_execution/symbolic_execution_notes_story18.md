# Symbolic execution notes: disqualify() and recompute_rankings() (Story 18)

## disqualify(): O = disqualified, S = submissions, T = team, R = reason, L = role

| Path | Path condition | Result |
|------|----------------|--------|
| D1 | L != admin | Only an admin can disqualify |
| D2 | L = admin, O not a dict | Invalid disqualified list |
| D3 | O a dict, S not a list | Invalid submissions |
| D4 | S a list, T not text | Invalid team |
| D5 | T text, R not text or longer than 200 | Invalid reason |
| D6 | R valid, T in O | Already disqualified |
| D7 | T not in O, no submission of T in S | Team not found |
| D8 | T not in O, a submission of T in S | O + {T: R} |

## recompute_rankings(): one step of the loop over the scoreboard rows

| Path | Path condition | Result |
|------|----------------|--------|
| R1 | O not a dict | Invalid disqualified list |
| R2 | build_scoreboard fails | its message |
| R3 | no rows | empty list |
| R4 | row team in O | listed last, rank None |
| R5 | team not in O, (solved, penalty) != previous | rank = active teams so far + 1 |
| R6 | team not in O, (solved, penalty) = previous | same rank as the team before |

## Concolic testing (run order)

1. role P, valid data: D1. Negate L != admin: role admin reaches D2 to D8.
2. Each next input negates the last failed check, until all checks pass (D8).
3. For the loop: no rows (R3), one active row (R5), negate "team not in O" (R4), add a second row
   with the same key (R6).

Each input is a test in `test_disqualify_symbolic_execution.py`.
