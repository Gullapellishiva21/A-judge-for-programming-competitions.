# Evidence for issues #35 - #43

| Issue | User story | Code | Evidence |
|---|---|---|---|
| #35 | Time complexity | `judge/analysis.py` | `check_spg30_output.txt` lines `#35` |
| #36 | Space complexity | `judge/analysis.py` | `check_spg30_output.txt` lines `#36` |
| #37 | Ranking system | `judge/ranking.py`, `judge/scoring.py` | `check_spg30_output.txt` lines `#37` |
| #38 | Submit source code | `judge/submissions.py` | `check_member_c_output.txt`, `app_menu_demo.txt` |
| #39 | Auto verify the code | `judge/submissions.py` | `check_member_c_output.txt` |
| #40 | Configure requirements | `judge/contests.py` | `check_spg30_output.txt` lines `#40` |
| #41 | Automatic feedback | `judge/feedback.py` | `check_spg30_output.txt` lines `#41` |
| #42 | Leaderboard and comparison | `judge/system.py`, `judge/ranking.py` | `check_system_output.txt`, screenshot |
| #43 | Scalability | `judge/analysis.py` | `check_spg30_output.txt` lines `#43` |

- `test_summary.txt`: number of tests and result for each technique. This run had no coverage
  package installed. For coverage run `python run_tests.py --html` after `pip install -r requirements.txt`.
- `<technique>_results.txt`: every test by name with its result.
- `screenshots/leaderboard_category_partition_tests.png`: 8 leaderboard tests run on a Windows PC,
  when the test folder was still called `kk123`.

The `.txt` files were produced on Linux with Python 3.
