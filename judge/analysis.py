"""Measuring how a solution grows: time (#35), space (#36) and scalability (#43).

A solution is run on inputs of growing size. The measured seconds and memory are
fitted to the usual growth classes and the best fitting class is reported.
This is an ESTIMATE from measurements, not a proof: neighbouring classes such as
O(n) and O(n log n) are hard to tell apart.
"""

import json
import math
import os
import random
import subprocess
import sys
import tempfile

from judge import JudgeError

GROWTH = (
    ("O(1)", lambda n: 1.0),
    ("O(log n)", lambda n: math.log2(n)),
    ("O(n)", lambda n: float(n)),
    ("O(n log n)", lambda n: n * math.log2(n)),
    ("O(n^2)", lambda n: float(n) ** 2),
    ("O(n^3)", lambda n: float(n) ** 3),
    ("O(2^n)", lambda n: 2.0 ** n),
)
CLASS_NAMES = tuple(name for name, _ in GROWTH)
INPUT_KINDS = {"number": "{n}", "list": "{n}\n{list}"}
PLACEHOLDERS = ("{n}", "{list}", "{word}")
MIN_SIZES = 4
FLAT_RATIO = 0.20          # less change than this counts as constant
TIME_NOISE = 0.002         # seconds: smaller changes are measurement noise
MEMORY_NOISE = 4096        # bytes
MAX_EXPONENT = 1000        # O(2^n) is only tried up to this size

# Runs in its own process, so start-up time is not part of the measurement.
RUNNER = """
import json, sys, time, tracemalloc
source_path, report_path, mode = sys.argv[1:4]
with open(source_path, encoding="utf-8") as handle:
    code = compile(handle.read(), "solution.py", "exec")
scope = {"__name__": "__main__"}
if mode == "memory":
    tracemalloc.start()
start = time.perf_counter()
try:
    exec(code, scope)
except SystemExit as stop:
    if stop.code not in (None, 0):
        raise
seconds = time.perf_counter() - start
peak = tracemalloc.get_traced_memory()[1] if mode == "memory" else 0
with open(report_path, "w") as handle:
    json.dump({"seconds": seconds, "peak": peak}, handle)
"""


def class_index(name):
    """Position of a growth class, slowest growing first."""
    if name not in CLASS_NAMES:
        raise JudgeError("complexity must be one of " + ", ".join(CLASS_NAMES))
    return CLASS_NAMES.index(name)


def _fit_error(xs, values, floor):
    """Squared RELATIVE error of the best values = a + b*x with a >= 0 and b >= 0.

    Relative errors give small and large inputs the same say, so one noisy
    measurement of the largest input cannot decide the result alone.
    Values below ``floor`` are not weighted any higher than ``floor`` itself.
    """
    weights = [1.0 / max(value, floor) ** 2 for value in values]
    total = sum(weights)
    mean_x = sum(w * x for w, x in zip(weights, xs)) / total
    mean_v = sum(w * v for w, v in zip(weights, values)) / total
    spread = sum(w * (x - mean_x) ** 2 for w, x in zip(weights, xs))
    slope = sum(w * (x - mean_x) * (v - mean_v)
                for w, x, v in zip(weights, xs, values)) / spread
    base = mean_v - slope * mean_x
    if slope < 0:
        slope, base = 0.0, mean_v
    elif base < 0:
        base = 0.0
        slope = (sum(w * x * v for w, x, v in zip(weights, xs, values))
                 / sum(w * x * x for w, x in zip(weights, xs)))
    return sum(w * (base + slope * x - v) ** 2 for w, x, v in zip(weights, xs, values))


def estimate_growth(sizes, values, noise=0.0):
    """Return the growth class that fits ``values`` measured at ``sizes`` best."""
    if len(sizes) != len(values):                                     # B1
        raise ValueError("sizes and values must have the same length")
    if len(sizes) < MIN_SIZES:                                        # B2
        raise ValueError("at least %d sizes are needed" % MIN_SIZES)
    if sizes[0] < 1 or any(b <= a for a, b in zip(sizes, sizes[1:])):  # B3
        raise ValueError("sizes must be positive and increasing")
    if min(values) < 0:                                               # B4
        raise ValueError("measurements cannot be negative")
    change = max(values) - min(values)
    if change <= noise or change <= FLAT_RATIO * max(values):         # B5
        return "O(1)"
    scaled = [v / max(values) for v in values]
    floor = max(noise / max(values), 0.001)
    best_name, best_error = None, None
    for name, function in GROWTH[1:]:                                 # B6 (loop)
        if name == "O(2^n)" and sizes[-1] > MAX_EXPONENT:             # too large to compute
            continue
        xs = [function(n) for n in sizes]
        error = _fit_error([x / xs[-1] for x in xs], scaled, floor)
        if best_error is None or error < best_error - 1e-12:          # B7
            best_name, best_error = name, error
    return best_name


def input_template(kind):
    """``number``, ``list`` or an own template such as ``{n} {n}`` or ``{word}``."""
    template = INPUT_KINDS.get(kind, kind)
    if not any(placeholder in template for placeholder in PLACEHOLDERS):
        raise JudgeError("input must be number, list or a text with " + ", ".join(PLACEHOLDERS))
    return template


def make_inputs(kind, sizes, seed=1):
    """Inputs of growing size: {n} is the size, {list} n integers, {word} n letters."""
    template = input_template(kind)
    rng = random.Random(seed)
    inputs = []
    for size in sizes:
        text = template.replace("{n}", str(size))
        if "{list}" in text:
            text = text.replace("{list}", " ".join(str(rng.randint(0, 10 ** 6))
                                                   for _ in range(size)))
        if "{word}" in text:
            text = text.replace("{word}", "".join(rng.choices("abcdefghij", k=size)))
        inputs.append((size, text + "\n"))
    return inputs


def _run_once(source, input_text, time_limit, mode):
    with tempfile.TemporaryDirectory() as folder:
        source_path = os.path.join(folder, "solution.py")
        report_path = os.path.join(folder, "report.json")
        with open(source_path, "w", encoding="utf-8") as handle:
            handle.write(source)
        try:
            result = subprocess.run([sys.executable, "-I", "-c", RUNNER, source_path,
                                     report_path, mode], input=input_text,
                                    capture_output=True, text=True, timeout=time_limit)
        except subprocess.TimeoutExpired:
            return "TLE", None
        if result.returncode != 0 or not os.path.exists(report_path):
            return "RE", None
        with open(report_path, encoding="utf-8") as handle:
            return "OK", json.load(handle)


def measure_run(source, input_text, time_limit, repeats=5):
    """Return (status, seconds, peak_bytes). The fastest of ``repeats`` runs counts."""
    times = []
    for _ in range(repeats):
        status, report = _run_once(source, input_text, time_limit, "time")
        if status != "OK":
            return status, None, None
        times.append(report["seconds"])
    # tracing memory slows a program down, so it gets its own run and more time
    status, report = _run_once(source, input_text, time_limit * 10, "memory")
    if status != "OK":
        return status, None, None
    return "OK", min(times), report["peak"]


def measure_scalability(source, inputs, time_limit=5, repeats=5):
    """Run ``source`` on every (size, text) input and describe how it grows."""
    rows = []
    status = "OK"
    for size, text in inputs:
        status, seconds, peak = measure_run(source, text, time_limit, repeats)
        if status != "OK":
            break
        rows.append({"size": size, "seconds": round(seconds, 6), "peak_bytes": peak})
    report = {"status": status, "runs": rows, "time_class": None, "space_class": None,
              "largest_size": rows[-1]["size"] if rows else 0}
    if len(rows) >= MIN_SIZES:
        sizes = [row["size"] for row in rows]
        report["time_class"] = estimate_growth(sizes, [r["seconds"] for r in rows], TIME_NOISE)
        report["space_class"] = estimate_growth(sizes, [r["peak_bytes"] for r in rows],
                                                MEMORY_NOISE)
    return report
