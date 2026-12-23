"""Run every spg30 test package with coverage and print a summary table.

    python run_tests.py            # all 10 packages, table of tests + coverage
    python run_tests.py --html     # also writes an HTML report per package to htmlcov/

Coverage is measured on scoring, storage, analysis, ranking, feedback and submissions
with statement AND branch coverage switched on.
"""

import io
import os
import re
import subprocess
import sys

try:
    import coverage
except ImportError:          # tests still run, only the coverage column is missing
    coverage = None

ROOT = os.path.dirname(os.path.abspath(__file__))
USERNAME = "spg30"
INCLUDE = ["judge/scoring.py", "judge/storage.py", "judge/analysis.py", "judge/ranking.py",
           "judge/feedback.py", "judge/submissions.py", "spg30/disqualify.py"]
TECHNIQUES = [
    ("blackbox", "category_partition"),
    ("blackbox", "boundary_value"),
    ("blackbox", "combinatorial"),
    ("blackbox", "random_testing"),
    ("whitebox", "statement_coverage"),
    ("whitebox", "branch_coverage"),
    ("whitebox", "condition_coverage"),
    ("whitebox", "path_coverage"),
    ("whitebox", "symbolic_execution"),
    ("whitebox", "concolic_testing"),
]


def find_username_folder():
    """Check that the student's own test folder exists (teammates have folders too)."""
    if os.path.isdir(os.path.join(ROOT, USERNAME, "test", "blackbox")):
        return USERNAME
    raise SystemExit("No %s/test/blackbox folder found in %s" % (USERNAME, ROOT))


def run_package(package_dir, data_file):
    command = [sys.executable, "-m", "coverage", "run", "--branch",
               "--data-file=" + data_file, "--include=" + ",".join(INCLUDE),
               "-m", "unittest", "discover", "-s", package_dir, "-t", "."]
    if coverage is None:
        command = [sys.executable, "-m", "unittest", "discover", "-s", package_dir, "-t", "."]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    output = result.stdout + result.stderr
    ran = re.search(r"Ran (\d+) test", output)
    failed = re.search(r"failures=(\d+)", output)
    errors = re.search(r"errors=(\d+)", output)
    return (int(ran.group(1)) if ran else 0,
            int(failed.group(1)) if failed else 0,
            int(errors.group(1)) if errors else 0,
            result.returncode == 0, output)


def show(percent):
    return "n/a" if percent is None else "%.1f%%" % percent


def main():
    html = "--html" in sys.argv
    username = find_username_folder()
    print("Tests for user folder:", username)
    if coverage is None:
        print("coverage is not installed: running the tests without measuring coverage\n")
    else:
        print("Coverage measured on:", ", ".join(INCLUDE), "(statements + branches)\n")
    header = "%-10s %-20s %6s %6s %8s %9s" % ("Type", "Technique", "Tests", "Failed", "Result", "Coverage")
    print(header)
    print("-" * len(header))
    totals, data_files, all_ok = 0, [], True
    for kind, technique in TECHNIQUES:
        package_dir = os.path.join(username, "test", kind, technique)
        data_file = os.path.join(ROOT, ".coverage_" + technique)
        ran, failed, errors, ok, output = run_package(package_dir, data_file)
        percent = None
        if coverage is not None:
            cov = coverage.Coverage(data_file=data_file)
            cov.load()
            percent = cov.report(file=io.StringIO())
            data_files.append(data_file)
            if html:
                cov.html_report(directory=os.path.join(ROOT, "htmlcov", technique))
        ok = ok and ran > 0
        print("%-10s %-20s %6d %6d %8s %9s" % (kind, technique, ran, failed + errors,
                                               "PASS" if ok else "FAIL", show(percent)))
        if not ok:
            all_ok = False
            print(output)
        totals += ran
    print("-" * len(header))
    combined = None
    if coverage is not None:
        total = coverage.Coverage(data_file=os.path.join(ROOT, ".coverage"))
        total.combine(data_files, keep=True)
        total.save()
        combined = total.report(file=io.StringIO())
    print("%-31s %6d %15s %9s" % ("TOTAL / all techniques together", totals,
                                  "ALL PASS" if all_ok else "SOME FAIL", show(combined)))
    if html and coverage is not None:
        print("\nHTML reports written to htmlcov/<technique>/index.html")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
