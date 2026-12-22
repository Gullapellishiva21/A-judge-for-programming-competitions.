# Judge System for Programming Competitions (CO7095 – Project 21)

A backend judge system with a text menu: user accounts and teams, contests and problems,
submitting and automatically judging Python solutions, ICPC-style scoreboard with freeze,
statistics, CSV export and backups. Data is kept in a JSON text file (no database, no GUI).

## Project layout

```
judge/                 application code
  users.py             Member A  - accounts, login, roles, teams        (A1-A9)
  contests.py          Member B  - contests, problems, test cases       (B1-B9)
  submissions.py       Member C  - submit, run, judge, rejudge, history (C1-C9)
  scoring.py           Member D  - score, penalty, ranking, freeze, difficulty (D3-D6, D9)
  storage.py           Member D  - save/load, CSV export, backup/restore (D1, D2, D7, D8)
  system.py            Group     - JudgeSystem facade used by the menu
  analysis.py            time, space and scalability measurements   (#35, #36, #43)
  ranking.py             ranking solutions, comparing teams         (#37, #42)
  feedback.py            automatic feedback on submissions          (#41)
main.py                text menu (run this to use the system)
run_tests.py           runs every spg30 test package with coverage
check_spg30.py         quick check of issues #35 - #43
spg30/test/blackbox/<technique>/   black-box tests
spg30/test/whitebox/<technique>/   white-box tests, symbolic execution, concolic testing
docs/symbolic_execution.md  symbolic execution trees, path conditions, concolic iterations
spg30/evidence/        saved test output (see EVIDENCE.md)
mak80/, sm1471/        user stories and tests of the other team members
```

## 1. Open in PyCharm (Percy Gee lab or own computer)
1. Clone or unzip the project. Open PyCharm and choose **File → Open**. Select the project folder (the one that contains `main.py`) and click **Open**.
2. Set up the interpreter: **Settings → Project → Python Interpreter → Add Interpreter → Add Local Interpreter → Virtualenv → OK**. Use Python 3.10 or newer.
3. Open **Terminal** at the bottom of PyCharm and run:
   ```
   pip install -r requirements.txt
   ```
   The only extra package is `coverage`.

## 2. Run the program
```
python main.py
```
Or right-click `main.py` and choose **Run**. Choose **3** to load demo data, then **2** to log in.

| User | Password | Role |
|---|---|---|
| admin | Admin@123 | admin |
| judge1 | Judge@123 | judge |
| alice, bob, carol | Pass@1234 | contestant (alice+bob = team Alpha, carol = team Bravo) |

The demo contest `C1` is running. It has problems `P1` (Sum of Two) and `P2` (Reverse Word).
To submit a solution, log in as alice and choose 6. Enter `C1`, then `P1`, then `t`, type the code, and finish with a line containing only `END`:
```
a, b = map(int, input().split())
print(a + b)
END
```
The result is `AC (3/3 tests, 100.00 points)`. Data is saved in `data/judge_data.json`.

## 3. Run all tests with coverage (one command)
```
python run_tests.py
python run_tests.py --html      # also writes htmlcov/<technique>/index.html
```

## 4. Run one technique at a time
To run the tests:
```
python -m unittest discover -s spg30/test/blackbox/category_partition -t . -v
```
To measure coverage of that package:
```
python -m coverage run --branch --include="judge/*" -m unittest discover -s spg30/test/blackbox/category_partition -t .
python -m coverage report -m
python -m coverage html          # open htmlcov/index.html in a browser
```
Technique folders:
- `blackbox/`: `category_partition`, `boundary_value`, `combinatorial`, `random_testing`
- `whitebox/`: `statement_coverage`, `branch_coverage`, `condition_coverage`, `path_coverage`, `symbolic_execution`, `concolic_testing`

In PyCharm you can also right-click any test folder and choose **Run 'Python tests in …'**. **More Run/Debug → Run with Coverage** shows the coverage.

## 5. Measuring and ranking solutions
Log in as admin. Use **19** to set the requirements of a problem, **20** to measure an accepted
submission and **21** to rank the measured solutions. Contestants use **11** to compare their team
with the others.

The measurement needs to know what an input of size n looks like: `number`, `list`, or a template
such as `{n} {n}` (Sum of Two) or `{word}` (Reverse Word).

The complexity is estimated from measurements, so neighbouring classes such as O(n) and O(n log n)
can be mixed up; the ranking treats these two as equal. Submitted code runs in a separate process with a time limit, but not in a sandbox:
only run code from people you trust.
