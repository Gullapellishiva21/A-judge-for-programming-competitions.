# Symbolic execution and concolic notes, Story 18 (disqualify a participant)

Symbolic inputs: standings = S (rows with team, solved, penalty), disqualified = D (items with team and reason), team = T, reason = R.

## _check_standings paths
| Path | Path condition | Result |
|---|---|---|
| K1 | S is not a list | "Invalid standings" |
| K2 | a row is not a dict, or a key is missing | "Invalid standings" |
| K3 | team is not a non-blank str | "Invalid standings" |
| K4 | solved is not an int, or is a bool, or < 0 | "Invalid standings" |
| K5 | penalty is not a number, or is a bool, or < 0 | "Invalid standings" |
| K6 | two rows have the same team name (ignoring case and spaces) | "Duplicate team" |
| K7 | all rows valid and distinct | None |

## recompute_rankings paths
| Path | Path condition | Result |
|---|---|---|
| R1 | _check_standings returns an error | (False, error) |
| R2 | S valid AND D is not a valid list | (False, "Invalid disqualified list") |
| R3 | all valid, row i has the same solved and penalty as row i - 1 | row i gets the previous rank |
| R4 | all valid, the tie condition is false | row i gets rank i + 1 |
| R5 | disqualified teams are removed before ranking | removed teams are not in the result |

## disqualify_participant paths
| Path | Path condition | Result |
|---|---|---|
| D1 | S invalid | (False, error) |
| D2 | D invalid | (False, "Invalid disqualified list") |
| D3 | T is not a non-blank str | (False, "Invalid team") |
| D4 | R is not a non-blank str | (False, "Invalid reason") |
| D5 | len(R.strip()) > 200 | (False, "Reason too long") |
| D6 | no row matches T (ignoring case) | (False, "Team not found") |
| D7 | T is already in D | (False, "Already disqualified") |
| D8 | all conditions valid | (True, new disqualified list and new rankings) |

## Concolic runs
1. Reason of 200 characters passes D5. Negate it with 201 characters.
2. Team "red" matches a row and passes D6. Negate it with a team that is not in the standings.
3. D is empty and passes D7. Negate it by adding the team to D.
4. Two rows with equal penalty take the tie branch in R3. Negate it by changing one penalty.
5. Two rows with equal solved take the tie branch in R3. Negate it by changing one solved count.

Rewrite this in your own words and draw the symbolic execution tree for the report.
