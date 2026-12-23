# Symbolic execution and concolic notes, Story 17 (clarification requests)

Symbolic inputs: R = requests list, T = team, P = problem, Q = question, M = minute, I = request id, A = answer, J = judge, S = status filter.

## submit_clarification paths
| Path | Path condition | Result |
|---|---|---|
| S1 | R is not a list | (False, "Invalid requests") |
| S2 | R is a list AND T is not a non-blank str | (False, "Invalid team") |
| S3 | as S2 AND P is not a non-blank str | (False, "Invalid problem") |
| S4 | as S3 AND Q is not a non-blank str | (False, "Invalid question") |
| S5 | as S4 AND len(Q.strip()) > 500 | (False, "Question too long") |
| S6 | as S5 AND M is not an int >= 0 (a bool is rejected) | (False, "Invalid minute") |
| S7 | all conditions valid | (True, R plus one open entry with id len(R) + 1) |

## answer_clarification paths
| Path | Path condition | Result |
|---|---|---|
| A1 | R is not a list | (False, "Invalid requests") |
| A2 | I is not an int, or I is a bool | (False, "Invalid request id") |
| A3 | A is not a non-blank str | (False, "Invalid answer") |
| A4 | J is not a non-blank str | (False, "Invalid judge") |
| A5 | M is not an int >= 0 | (False, "Invalid minute") |
| A6 | no entry has id == I | (False, "Request not found") |
| A7 | entry id == I AND status == answered | (False, "Already answered") |
| A8 | entry id == I AND status == open AND M < entry minute | (False, "Answer before question") |
| A9 | entry id == I AND status == open AND M >= entry minute | (True, entry marked answered) |

## list_clarifications paths
| Path | Path condition | Result |
|---|---|---|
| L1 | R is not a list | (False, "Invalid requests") |
| L2 | S is not None AND S not in (open, answered) | (False, "Invalid status") |
| L3 | no filter is set | all entries |
| L4 | S is set | entries with that status |
| L5 | T is set | entries of that team |
| L6 | P is set | entries of that problem |
| L7 | S, T and P are all set | entries matching all three |

## Concolic runs
1. Minute 0 passes the "M >= 0" condition. Negate it with minute -1 to reach S6.
2. Answer minute equal to the question minute passes A8. Negate it with a smaller minute.
3. Request id that matches an entry reaches A9. Negate it with a different id to reach A6.
4. Question of 500 characters passes S5. Negate it with 501 characters.

Rewrite this in your own words and draw the symbolic execution tree for the report.
