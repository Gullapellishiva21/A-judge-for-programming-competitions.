# Symbolic execution and concolic notes, Story 8 (export_results_report)

Symbolic inputs: standings = S (a list of rows with team, solved, penalty), name = N, format = F.

## Paths
| Path | Path condition | Result |
|---|---|---|
| E1 | N is not a non-blank str | (False, "Invalid contest name") |
| E2 | N valid AND F not in (text, csv, json) | (False, "Invalid format") |
| E3 | as E2 AND S is not a list | (False, "Invalid standings") |
| E4 | S is a list AND a row is not a dict with the three keys | (False, "Invalid standings") |
| E5 | as E4 AND team is not a non-blank str | (False, "Invalid standings") |
| E6 | as E5 AND solved is a bool, or not an int, or < 0 | (False, "Invalid standings") |
| E7 | as E6 AND penalty is not a number or < 0 | (False, "Invalid standings") |
| E8 | as E7 AND two rows share a team name (ignoring case) | (False, "Duplicate team") |
| R1 | all valid AND F == json | JSON report |
| R2 | all valid AND F == csv | CSV report |
| R3 | all valid AND F == text AND S is empty | text report with "No teams" |
| R4 | all valid AND F == text AND S not empty | text report with ranked rows |
| K1 | in ranking: solved[i] == solved[i-1] AND penalty[i] == penalty[i-1] | row gets the previous rank |
| K2 | in ranking: the condition above is false | row gets rank i + 1 |

## Concolic runs
1. One team (a, 1, 10), csv. Both tie conditions are not reached. Add a second team.
2. Two teams with equal solved and penalty. The tie condition is true. Negate the penalty equality.
3. Penalty 10 and 11. The penalty equality is false, so the rank is 2. Negate the solved equality.
4. Solved 1 and 2. The solved equality is false, so ranks are 1 and 2.

Rewrite this in your own words and draw the symbolic execution tree for the report.
