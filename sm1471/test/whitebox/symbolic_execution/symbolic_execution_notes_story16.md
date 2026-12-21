# Symbolic execution and concolic notes, Story 16 (get_contest_analytics)

Symbolic input: submissions = S (a list). Each element s has fields team, problem, minute, verdict.

## Paths in the validation part
| Path | Path condition | Result |
|---|---|---|
| V1 | S is not a list | (False, "Invalid submissions") |
| V2 | S is a list AND some s is not a dict, or a key is missing | (False, "Invalid submission") |
| V3 | all s are dicts with keys AND team is not a str, or team.strip() == "" | (False, "Invalid submission") |
| V4 | as V3 AND problem is not a str, or problem.strip() == "" | (False, "Invalid submission") |
| V5 | as V4 AND minute is not a number (or is a bool) OR minute < 0 | (False, "Invalid submission") |
| V6 | as V5 AND verdict is not a str OR verdict.strip() == "" | (False, "Invalid submission") |

## Paths in the counting part (all validation conditions false)
| Path | Path condition | Result |
|---|---|---|
| C1 | len(S) == 0 | totals 0, easiest and hardest None |
| C2 | one s with verdict != "AC" | accepted 0, first_solve_minute None |
| C3 | one s with verdict == "AC" | accepted 1, first_solve_minute = minute |
| C4 | two AC on one problem AND minute2 < minute1 | first_solve_minute = minute2 |
| C5 | two AC on one problem AND minute2 >= minute1 | first_solve_minute = minute1 |
| C6 | per_problem is not empty | easiest and hardest are set |

## Concolic runs (concrete run, then negate one condition)
1. Run 1: [x, P, 3, AC]. The AC condition is true and first_solve is None. Negate AC.
2. Run 2: [x, P, 3, WA] and [x, P, 4, AC]. Negate first_solve is None, so a second AC is needed.
3. Run 3: two AC with minutes 4 then 3. Negate minute < first_solve to get 3 then 4.
4. Run 4: AC at 4, WA at 3. Shows that a rejected earlier submission does not set the first solve.

Rewrite this in your own words and draw the tree for the report.
