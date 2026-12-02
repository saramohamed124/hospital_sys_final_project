# BIS-EV-23-HS | AFTER: same behaviour, rules moved into named tables
AGE = [(lambda v: v < 1, 20), (lambda v: v < 5, 12), (lambda v: v >= 65, 15)]
TEMP = [(lambda v: v >= 40.0, 25), (lambda v: v >= 38.5, 15), (lambda v: v < 35.0, 20)]
PULSE = [(lambda v: v > 130, 25), (lambda v: v > 110, 15), (lambda v: v < 45, 25)]
SPO2 = [(lambda v: v < 90, 30), (lambda v: v < 94, 15)]
PAIN = [(lambda v: v >= 8, 10), (lambda v: v >= 5, 5)]
LEVELS = [(60, "CRITICAL"), (35, "URGENT"), (15, "SEMI")]


def _points(value, rules):
    for test, pts in rules:
        if test(value):
            return pts
    return 0


def _level(score):
    for limit, name in LEVELS:
        if score >= limit:
            return name
    return "ROUTINE"


def triage(age, temp, pulse, spo2, pain):
    score = (_points(age, AGE) + _points(temp, TEMP) + _points(pulse, PULSE)
             + _points(spo2, SPO2) + _points(pain, PAIN))
    return _level(score)
