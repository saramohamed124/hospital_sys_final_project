# BIS-EV-23-HS | BEFORE: smelly ER triage function (deliberately bad)
def triage(age, temp, pulse, spo2, pain):
    score = 0
    if age < 1:
        score = score + 20
    else:
        if age < 5:
            score = score + 12
        else:
            if age >= 65:
                score = score + 15
    if temp >= 40.0:
        score = score + 25
    else:
        if temp >= 38.5:
            score = score + 15
        else:
            if temp < 35.0:
                score = score + 20
    if pulse > 130:
        score = score + 25
    else:
        if pulse > 110:
            score = score + 15
        else:
            if pulse < 45:
                score = score + 25
    if spo2 < 90:
        score = score + 30
    else:
        if spo2 < 94:
            score = score + 15
    if pain >= 8:
        score = score + 10
    else:
        if pain >= 5:
            score = score + 5
    if score >= 60:
        return "CRITICAL"
    else:
        if score >= 35:
            return "URGENT"
        else:
            if score >= 15:
                return "SEMI"
            else:
                return "ROUTINE"
