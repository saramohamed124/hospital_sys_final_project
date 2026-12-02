# BIS-EV-23-HS | Behaviour-equivalence test + faulty-refactoring check
import random
import smelly
import refactored


def gen(n=10000, seed=42):
    r = random.Random(seed)
    return [(r.randint(0, 100), round(r.uniform(33, 42), 1), r.randint(30, 160),
             r.randint(80, 100), r.randint(0, 10)) for _ in range(n)]


def mismatches(f, g, cases):
    return [c for c in cases if f(*c) != g(*c)]


VARIANTS = {
    "F1: age >= 65 became > 65": ("v >= 65", "v > 65"),
    "F2: pulse > 110 became >= 110": ("v > 110", "v >= 110"),
    "F3: spo2 < 94 became < 93": ("v < 94", "v < 93"),
}


def faulty_report(cases):
    src = open(refactored.__file__).read()
    out = []
    for name, (old, new) in VARIANTS.items():
        assert old in src
        ns = {}
        exec(src.replace(old, new), ns)
        bad = mismatches(smelly.triage, ns["triage"], cases)
        out.append({"faulty variant": name, "caught": len(bad) > 0, "mismatching inputs": len(bad)})
    return out
