"""Automatic feedback on submissions (#41). Hidden test data is never shown."""

HINTS = {
    "WA": "The program ran but printed a wrong answer.",
    "TLE": "The program was too slow. Look for a faster algorithm or an endless loop.",
    "RE": "The program crashed. Check input reading, indexes and division by zero.",
}


def build_feedback(verdict, passed, total, source, failed_number=None, failed_test=None,
                   time_limit=None):
    """Return the feedback text for one judged submission."""
    if verdict == "AC":
        return "Accepted: all %d tests passed." % total
    if verdict == "CE":
        try:
            compile(source, "solution.py", "exec")
        except SyntaxError as error:
            return "Syntax error on line %s: %s." % (error.lineno, error.msg)
        return "The code could not be compiled."
    if verdict not in HINTS:
        raise ValueError("unknown verdict: " + str(verdict))
    lines = [HINTS[verdict], "Passed %d of %d tests." % (passed, total)]
    if verdict == "TLE" and time_limit is not None:
        lines.append("The time limit is %d s per test." % time_limit)
    if failed_test is not None:
        if failed_test["sample"]:
            lines.append("First failure: test %d (sample). Input %r, expected %r." % (
                failed_number, failed_test["input"], failed_test["output"]))
        else:
            lines.append("First failure: test %d (hidden)." % failed_number)
    return " ".join(lines)
