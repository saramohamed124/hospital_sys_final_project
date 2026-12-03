# BIS-EV-23-HS | Streamlit dashboard. Run: streamlit run app.py
import inspect
import pandas as pd
import streamlit as st
import smelly, refactored, detector, equivalence, finance

st.set_page_config(page_title="BIS-EV-23-HS", layout="wide")
# ---- Slide-deck look: edit these 4 colours to match your template exactly ----
BLUE, CORAL, TEAL, SKY = "#2F6BDF", "#E0574D", "#5CCBB0", "#E8F0FD"
st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@500;700&family=Poppins:wght@400;600&display=swap');
:root {{ --blue:{BLUE}; --coral:{CORAL}; --teal:{TEAL}; --sky:{SKY}; }}
.stApp {{ background: var(--sky); font-family:'Poppins',sans-serif; color:#2B2D42; }}
.block-container {{ background:#fff; border-radius:28px; padding:2.2rem 2.5rem !important;
  margin-top:1.2rem; box-shadow:0 8px 30px rgba(47,107,223,.12); }}
h1,h2,h3,h4 {{ font-family:'Fredoka',sans-serif !important; color:var(--blue) !important; font-weight:700; }}
.dots span {{ display:inline-block; width:14px; height:14px; border-radius:50%; margin-right:8px; }}
.hl {{ color:var(--coral); }}
p{{ color: black; }}
[data-testid="stMetricValue"] {{ color:var(--blue); font-family:'Fredoka',sans-serif; }}
[data-testid="stMetricLabel"] {{ color:#555; }}
.stTabs [data-baseweb="tab"] {{ font-family:'Fredoka',sans-serif; font-size:1.02rem; }}
.stTabs [aria-selected="true"] {{ color:var(--coral) !important; }}
.stTabs [data-baseweb="tab-highlight"] {{ background:var(--coral) !important; }}
section[data-testid="stSidebar"] {{ background:#DCE8FB; }}
section[data-testid="stSidebar"] h2 {{ color:var(--coral) !important; }}
</style>
<div class="dots"><span style="background:{BLUE}"></span><span style="background:{CORAL}"></span><span style="background:{TEAL}"></span></div>
""",
    unsafe_allow_html=True,
)
st.markdown(
    "<h1>Refactor a Smelly Function and Prove Behaviour is Unchanged \u2013 <span class='hl'>Hospital information system</span></h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "**Code:** BIS-EV-23-HS &nbsp;|&nbsp; **Course:** Software and System Quality &nbsp;|&nbsp; **Prepared by:** Sara Mohamed Abdullah Mohamaden &nbsp;|&nbsp; **Supervisor:** Assoc. Prof. Mohamed Abd Elfattah"
)
st.caption(
    "Hospital information system | ER triage function | 7-year horizon | Decision maker: Hospital board. "
    "All money figures are illustrative teaching assumptions."
)


sb = st.sidebar
sb.header("Assumptions")
p = {
    "hours": sb.slider(
        "Refactoring effort (hours)", 10, 200, finance.DEFAULTS["hours"]
    ),
    "hourly": sb.number_input("Engineer rate ($/h)", value=finance.DEFAULTS["hourly"]),
    "incidents": sb.slider(
        "Incidents avoided per year", 0.0, 2.0, finance.DEFAULTS["incidents"], 0.05
    ),
    "incident_cost": sb.number_input(
        "Cost per incident ($)", value=finance.DEFAULTS["incident_cost"]
    ),
    "maint_saving": sb.number_input(
        "Maintenance saving ($/year)", value=finance.DEFAULTS["maint_saving"]
    ),
    "rate": sb.slider("Discount rate", 0.01, 0.20, finance.DEFAULTS["rate"], 0.01),
    "years": sb.slider("Horizon (years)", 3, 10, finance.DEFAULTS["years"]),
}
n = sb.slider("Random test inputs", 1000, 50000, 10000, 1000)
cases = equivalence.gen(n, seed=42)
bad = equivalence.mismatches(smelly.triage, refactored.triage, cases)
faulty = equivalence.faulty_report(cases)
S0 = detector.analyse(inspect.getsource(smelly))
S1 = detector.analyse(inspect.getsource(refactored))
m = finance.model(p)

t = st.tabs(
    [
        "1 Code",
        "2 Smells",
        "3 Equivalence",
        "4 Faulty refactorings",
        "5 Finance",
        "6 Sensitivity",
        "7 Decision memo",
        "Self-checks",
    ]
)
with t[0]:
    a, b = st.columns(2)
    a.subheader("Before (smelly)")
    a.code(inspect.getsource(smelly), "python")
    b.subheader("After (refactored)")
    b.code(inspect.getsource(refactored), "python")
with t[1]:
    st.dataframe(
        pd.DataFrame(S0)
        .assign(version="before")
        .pipe(lambda d: pd.concat([d, pd.DataFrame(S1).assign(version="after")])),
        use_container_width=True,
    )
    st.metric("Smells before", sum(r["smells"] for r in S0))
    st.metric("Smells after", sum(r["smells"] for r in S1))
    st.caption(f"Thresholds: {detector.LIMITS}")
with t[2]:
    st.metric("Inputs tested", n)
    st.metric("Mismatches", len(bad))

    if not bad:
        st.success(f"{n - len(bad)}/{n} outputs identical (seed 42)")
    else:
        st.error("Behaviour changed!")
        st.dataframe(pd.DataFrame(bad))

with t[3]:
    st.dataframe(pd.DataFrame(faulty), use_container_width=True)
    st.caption(
        "Each faulty variant is a deliberately wrong refactoring. The test suite must catch all of them."
    )
with t[4]:
    c = st.columns(4)
    c[0].metric("Payback (years)", f"{m['payback_years']:.2f}")
    c[1].metric("NPV ($)", f"{m['npv']:,.0f}")
    c[2].metric("ROI (PV basis)", f"{m['roi']:.0%}")
    c[3].metric("Cost / incident avoided ($)", f"{m['cost_per_incident']:,.0f}")
    st.write(
        f"Cost ${m['cost']:,.0f} | annual benefit ${m['annual_benefit']:,.0f} | BCR {m['bcr']:.2f} | break-even incidents/year {m['breakeven_incidents']:.3f}"
    )
    st.line_chart(
        pd.Series(
            [sum(m["flows"][: i + 1]) for i in range(len(m["flows"]))],
            name="Cumulative net benefit ($)",
        )
    )
with t[5]:
    st.dataframe(pd.DataFrame(finance.sensitivity(p)), use_container_width=True)
    st.dataframe(
        pd.DataFrame(
            {
                k: {"NPV": v["npv"], "Payback (y)": v["payback_years"]}
                for k, v in finance.scenarios(p).items()
            }
        ),
        use_container_width=True,
    )
with t[6]:
    ok = m["npv"] > 0 and not bad and all(f["caught"] for f in faulty)
    st.subheader("Memo to the Hospital Board")
    st.write(
        f"**Recommendation: {'GO' if ok else 'NO-GO'}.** Refactoring costs ${m['cost']:,.0f}. The tests found {len(bad)} behaviour differences in {n} inputs "
        f"and caught {sum(f['caught'] for f in faulty)}/{len(faulty)} faulty refactorings. Smells fell from {sum(r['smells'] for r in S0)} to {sum(r['smells'] for r in S1)}. "
        f"Payback {m['payback_years']:.2f} years, NPV ${m['npv']:,.0f} over {p['years']} years (illustrative)."
    )
    st.write(
        "**Limitations:** one function; synthetic inputs give strong evidence, not a proof; money figures are assumptions; the code tested is trusted, own code."
    )
with t[7]:
    checks = {
        "All outputs identical": not bad,
        "All faulty variants caught": all(f["caught"] for f in faulty),
        **finance.self_check(p),
    }
    for k, v in checks.items():
        st.write(("PASS: " if v else "FAIL: ") + k)
