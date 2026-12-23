"""Quick check of the user stories in issues #35 - #43 (run: python check_spg30.py)."""
import os
import tempfile
from datetime import datetime, timedelta

from judge import JudgeError, contests, ranking, submissions, users
from judge.system import JudgeSystem

folder = tempfile.TemporaryDirectory()
system = JudgeSystem(os.path.join(folder.name, "data.json"), os.path.join(folder.name, "backups"))
state = system.state
users.register_user(state, "admin", "Admin@123", "admin")
for name, team in (("alice", "Alpha"), ("carol", "Bravo"), ("dave", "Delta")):
    users.register_user(state, name, "Pass@1234")
    users.create_team(state, name, team)
created, start = datetime(2026, 12, 20, 9, 0), datetime(2026, 12, 20, 10, 0)
cid = contests.create_contest(state, "admin", "Winter Cup", "2026-12-20 10:00", 180, 0, created)
pid = contests.add_problem(state, "admin", cid, "Count Pairs",
                           "Read n and print the number of pairs, n(n-1)/2.", 100, 2, created)
contests.add_test_case(state, "admin", pid, "4\n", "6\n", True)
contests.add_test_case(state, "admin", pid, "10\n", "45\n", False)
for captain, team in (("alice", "Alpha"), ("carol", "Bravo"), ("dave", "Delta")):
    contests.register_team_for_contest(state, captain, cid, team, created)

SLOW = "n = int(input())\nc = 0\nfor i in range(n):\n    for j in range(i):\n        c += 1\nprint(c)\n"
FAST = "n = int(input())\nprint(n * (n - 1) // 2)\n"

rules = contests.set_requirements(state, "admin", pid, "O(n)", "O(n)", "number",
                                  (500, 1000, 2000, 4000))
print("#40 requirements:", rules)


def submit(who, code, minute):
    sid = submissions.submit_solution(state, who, cid, pid, "python", code,
                                      start + timedelta(minutes=minute))
    return sid, state["submissions"][sid]


for who, code, minute in (("alice", SLOW, 5), ("carol", FAST, 9), ("dave", "print(6)\n", 12),
                          ("dave", "print(1/0)\n", 14), ("dave", "print(\n", 16)):
    sid, result = submit(who, code, minute)
    print("#38 %s submitted %s" % (who, sid))
    print("#39 verdict %s, %d of %d tests" % (result["verdict"], result["passed"], result["total"]))
    print("#41 feedback:", result["feedback"])

for sid in ("S1", "S2"):
    report = ranking.analyse_submission(state, "admin", sid)
    print("#43 %s growth:" % sid, [(r["size"], "%.4fs" % r["seconds"]) for r in report["runs"]])
    print("#35 %s estimated time:" % sid, report["time_class"])
    print("#36 %s estimated space:" % sid, report["space_class"])
try:
    ranking.analyse_submission(state, "admin", "S3")
except JudgeError as error:
    print("#39 a wrong solution is not analysed or ranked ->", error)
for row in ranking.rank_solutions(state, pid):
    print("#37 rank %(rank)d: %(id)s %(team)s time %(time)s, missed: %(missed)s" % row)
for row in system.scoreboard(cid, "carol"):
    print("#42 leaderboard: %(rank)d %(team)s solved=%(solved)d penalty=%(penalty)d" % row)
print("#42 carol compared with the others:", system.compare_team(cid, "carol"))
system.save()
print("Saved and loaded again:", JudgeSystem(system.data_file).state == state)
folder.cleanup()
