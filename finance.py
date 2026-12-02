# BIS-EV-23-HS | Financial model (all defaults are ILLUSTRATIVE teaching assumptions)
DEFAULTS = {"hours": 60, "hourly": 75.0, "incidents": 0.3, "incident_cost": 12000.0,
            "maint_saving": 3000.0, "rate": 0.10, "years": 7}


def model(p):
    cost = p["hours"] * p["hourly"]
    ben = p["incidents"] * p["incident_cost"] + p["maint_saving"]
    r, n = p["rate"], int(p["years"])
    flows = [-cost] + [ben] * n
    npv = sum(f / (1 + r) ** t for t, f in enumerate(flows))
    annuity = (1 - (1 + r) ** -n) / r
    return {"cost": cost, "annual_benefit": ben, "payback_years": cost / ben if ben > 0 else float("inf"),
            "npv": npv, "roi": npv / cost if cost else 0, "bcr": (npv + cost) / cost if cost else 0,
            "cost_per_incident": cost / (p["incidents"] * n) if p["incidents"] > 0 else float("inf"),
            "breakeven_incidents": (cost / annuity - p["maint_saving"]) / p["incident_cost"],
            "flows": flows}


def self_check(p):
    m = model(p)
    cum = sum(m["flows"])
    return {"NPV equals sum of discounted flows": abs(m["npv"] - sum(f / (1 + p["rate"]) ** t for t, f in enumerate(m["flows"]))) < 1e-6,
            "Undiscounted total = benefit*years - cost": abs(cum - (m["annual_benefit"] * p["years"] - m["cost"])) < 1e-6,
            "NPV = 0 at break-even incident rate": abs(model({**p, "incidents": m["breakeven_incidents"]})["npv"]) < 1e-6}


def sensitivity(p, keys=("incidents", "incident_cost", "hours", "rate")):
    rows = []
    for k in keys:
        for f in (0.5, 1.5):
            m = model({**p, k: p[k] * f})
            rows.append({"assumption": k, "change": f"{int((f - 1) * 100):+d}%", "NPV": m["npv"], "payback_years": m["payback_years"]})
    return rows


def scenarios(p):
    w = model({**p, "incidents": p["incidents"] * .5, "hours": p["hours"] * 1.5})
    b = model({**p, "incidents": p["incidents"] * 1.5, "hours": p["hours"] * .75})
    return {"Worst": w, "Base": model(p), "Best": b}
