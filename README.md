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

 readme-sm1471
## sm1471 (Shayan Mohammed)

All my code is in `sm1471/`. My tests are in `sm1471/test/`. There is no GUI and no database. The program is text-based and uses Python only.

### 1. Uncompress the project

1. Copy the submitted `.zip` file to the lab computer (for example the Desktop).
2. Right-click the zip, choose Extract All, and extract it to a folder.
3. Open the extracted folder. It must contain the folders `sm1471/` (and the other members' folders) directly inside it.

### 2. Import the project into PyCharm (Percy Gee lab)

1. Open PyCharm and choose Open.
2. Select the extracted project folder (the one that contains `sm1471/`) and click OK. Choose "Trust Project" if asked.
3. If PyCharm asks for an interpreter, go to File, Settings, Project, Python Interpreter, and choose Add Interpreter, Add Local Interpreter, Virtualenv, then OK. Wait until the bottom bar stops showing "Indexing".
4. Open the Terminal tab at the bottom. The prompt must end in the project folder.

### 3. Compile and run the code

Python needs no separate compile step. To check that all my files compile:

```
python -m compileall sm1471
```

To run the interactive team registration (Story 10):

```
python -m sm1471.register_team
```

The other modules are functions that the tests call.

### 4. Run all my test cases

Run all my tests (Terminal, project root):

```
python -m unittest discover -s sm1471/test -t . -p "test_*.py"
```

The last lines must say `OK`.

Run only one group:

```
python -m unittest discover -s sm1471/test/blackbox -t . -p "test_*.py"
python -m unittest discover -s sm1471/test/whitebox -t . -p "test_*.py"
python -m unittest discover -s sm1471/test/whitebox/concolic_testing -t . -p "test_*.py"
```

Run one file (example):

```
python -m unittest sm1471.test.whitebox.concolic_testing.test_scoreboard_concolic
```

### 5. Measure coverage (coverage.py, branch coverage)

If `coverage` is not found, run `pip install coverage` first.

```
coverage run --branch -m unittest discover -s sm1471/test -t . -p "test_*.py"
coverage report -m --include="sm1471/*"
```

### My modules (user stories 10 to 18)

| Story | File | What it does |
| --- | --- | --- |
| 10 | `register_team.py` | Registers participants and teams, saves them to a file |
| 11 | `submission_rate_limiter.py` | Limits how often a team can submit |
| 12 | `plagiarism_detector.py` | Normalises code and checks similarity |
| 13 | `ioi_scoring.py` | IOI scoring of submissions |
| 14 | `testcases.py` | Adds, removes and lists test cases |
| 15 | `scoreboard.py` | Builds the scoreboard and the freeze |
| 16 | `contestanalytics.py` | Contest analytics (acceptance rates, easiest and hardest problem) |
| 17 | `clarificationrequest.py` | Clarification requests and answers |
| 18 | `disqualifyaparticipantandrecompute.py` | Disqualifies a team and recomputes the rankings |

### Test folders

- `sm1471/test/blackbox/` holds `category_partition`, `boundary_value` and `random_testing`.
- `sm1471/test/whitebox/` holds `statement_coverage`, `branch_coverage`, `condition_coverage`, `symbolic_execution` and `concolic_testing`.

### Notes

- **Testing techniques:** black-box = category partition, boundary value, random testing. White-box = statement, branch and condition coverage, symbolic execution and concolic testing.
- **Where the technique is named:** each test file starts with a comment or docstring that says which technique it uses and which tool (`unittest`, coverage.py).
- **Symbolic execution:** each path of a function gets a path condition, and one test is written per path.
- **Concolic testing:** each `test_runN` in `sm1471/test/whitebox/concolic_testing/` is one concolic run. It uses a concrete input, records the path taken, negates the last condition, and the next run uses a new input.
- **Concolic notes:** the trees, path conditions and run tables for stories 10 to 18 are in `sm1471/concolic_notes_sm1471.md` and in the report.
- **Test data:** `register_team.py` tests use a temporary file, so no `registrations.json` is created.
- **If a command fails:** make sure the Terminal is open at the project root, not inside `sm1471/`.

## Alfaz Khader (mak80)

Public GitHub repository: `https://github.com/Gullapellishiva21/A-judge-for-programming-competitions.` (the final full stop is part of the repository name).

### Set up
1. Unzip the submitted zip file. This creates the project folder. On a Percy Gee lab PC the steps are the same.
2. In PyCharm choose **File > Open** and select the project folder.
3. Open the **Terminal** in PyCharm and run `pip install -r requirements.txt`. It installs coverage, Flask, Flask-SQLAlchemy and Flask-Login.
4. This project was tested with Python 3.14.7. Python 3.10 or newer is needed.
5. Run every command below from the project root folder.

### My user stories
| Story | Feature | File |
|---|---|---|
| 1 | Create a contest with time window validation | `mak80/contest.py` |
| 2 | Login with role permissions | `app.py` (project root) |
| 3 | Verdict engine | `mak80/verdict.py` |
| 4 | ICPC-style penalty calculation | `mak80/icpc.py` |
| 5 | Add problems to a contest | `mak80/addproblem.py` |
| 6 | Rejudge a submission and update score | `mak80/rejudge.py` |
| 7 | Submission history with filters | `mak80/submissionhistory.py` |
| 8 | Export final results report | `mak80/exportfinalresult.py` |
| 9 | Save and load contest state to JSON | `mak80/saveandloadcontest.py` |

Story 2 is a small Flask web app. To try it, run `python app.py` and open `http://127.0.0.1:5000` in a browser. Its tests add temporary users to the local database and remove them afterwards.

### My tests
All tests are in `mak80/test`. Black-box tests are in `blackbox/category_partition`, `blackbox/boundary_value` and `blackbox/random_testing`. White-box tests are in `whitebox/statement_coverage`, `whitebox/branch_coverage`, `whitebox/condition_coverage`, `whitebox/symbolic_execution` and `whitebox/concolic_testing`.

Run all my tests with coverage:

```
coverage run --branch --omit="*/test/*,*/.venv/*" -m unittest discover -s mak80/test -t .
coverage report -m
```

Every test should pass and the output ends with `OK`.

To run one technique, change the folder after `-s`, for example:

```
coverage run --branch --omit="*/test/*,*/.venv/*" -m unittest discover -s mak80/test/whitebox/concolic_testing -t .
coverage report -m
```

### My results
| Technique | Folder | Tests | Coverage |
|---|---|---|---|
| Category partition | `blackbox/category_partition` | 267 | 99% |
| Boundary value | `blackbox/boundary_value` | 164 | 87% |
| Random testing | `blackbox/random_testing` | 88 | 88% |
| Statement coverage | `whitebox/statement_coverage` | 92 | 99% |
| Branch coverage | `whitebox/branch_coverage` | 173 | 99% |
| Condition coverage | `whitebox/condition_coverage` | 189 | 94% |
| Symbolic execution | `whitebox/symbolic_execution` | 146 | 93% |
| Concolic testing | `whitebox/concolic_testing` | 130 | 99% |

The only line not covered by the concolic run is line 125 of `app.py`. Screenshots of these runs are in `mak80/evidence`.