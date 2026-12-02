# BIS-EV-23-HS: Refactor a Smelly Function and Prove Behaviour is Unchanged

**Course:** Software and System Quality | **Scenario:** Hospital information system | **Decision maker:** Hospital board | **Horizon:** 7 years

> **In one sentence:** a messy hospital triage function is cleaned up (refactored), the clean version is proven to behave exactly like the old one, and the work is priced to show whether it pays for itself.

---

## 1. What this project does

| Step | Question it answers | Where |
|---|---|---|
| 1. Smelly function | What does risky code look like? | `smelly.py` |
| 2. Smell detector | How do we measure "messy" objectively? | `detector.py` |
| 3. Refactored function | Same behaviour, cleaner structure | `refactored.py` |
| 4. Equivalence test | Is the behaviour really unchanged? | `equivalence.py` |
| 5. Faulty refactorings | Would our tests catch a wrong refactoring? | `equivalence.py` |
| 6. Business case | Is it worth the money? | `finance.py` |
| 7. Dashboard | See and change everything interactively | `app.py` |

The function under test, `triage(age, temp, pulse, spo2, pain)`, ranks an emergency patient as `ROUTINE`, `SEMI`, `URGENT` or `CRITICAL`. A wrong change here could delay care, which is why proving "behaviour unchanged" matters more than the cleanup itself.

## 2. Key results (seed 42)

| Check | Result |
|---|---|
| Smells in the old function (ast detector) | **3** (lines, branches, magic numbers) |
| Smells in the refactored code | **0** |
| Random inputs compared (old vs new) | **10,000**, with **0** differences |
| Faulty refactorings caught | **3 of 3** (50, 56 and 321 differing inputs) |
| Payback / NPV / ROI (illustrative) | about **0.68 years** / about **$27,632** / about **614%** |
| Recommendation | **GO** |

The random test is strong evidence, not a mathematical proof. All money values are illustrative teaching assumptions, not market data.

## 3. How to run it (step by step)

You need **Python 3.9 or newer**. Check with `python --version`.

```bash
# 1. Get the files (download the ZIP from GitHub, or clone) and open a terminal in the folder
cd BIS-EV-23-HS

# 2. Install the two libraries (one time only)
pip install -r requirements.txt

# 3. Start the dashboard
streamlit run app.py
```

A browser tab opens at `http://localhost:8501`. If it does not, open that address manually. Press `Ctrl+C` in the terminal to stop it.

**Windows tip:** if `pip` is not recognised, use `python -m pip install -r requirements.txt` and `python -m streamlit run app.py`.

### Quick check without the dashboard

```bash
python -c "import equivalence, smelly, refactored; c = equivalence.gen(); print('differences:', len(equivalence.mismatches(smelly.triage, refactored.triage, c)))"
```

Expected output: `differences: 0`.

## 4. How to read the dashboard

Use the **left sidebar** to change assumptions. Every number on every tab updates immediately.

| Tab | What you see | What to look for |
|---|---|---|
| 1 Code | Old and new function side by side | Same inputs and outputs, very different structure |
| 2 Smells | Detector metrics per function | Smells drop from 3 to 0 |
| 3 Equivalence | Old vs new on N random inputs | Mismatches must be 0 |
| 4 Faulty refactorings | 3 deliberately wrong versions | "caught" must be True for all |
| 5 Finance | Payback, NPV, ROI, cost per incident | Payback in years; chart of cumulative net benefit |
| 6 Sensitivity | Inputs changed by -50% and +50%, plus worst/base/best | Does the decision survive uncertainty? |
| 7 Decision memo | One-page GO / NO-GO text for the board | Generated from the current numbers |
| Self-checks | Automatic PASS / FAIL checks | Everything should say PASS |

## 5. Assumptions (all illustrative)

Defaults live in `finance.py` (`DEFAULTS`) and can be changed in the sidebar.

| Assumption | Default |
|---|---|
| Refactoring effort | 60 hours |
| Engineer rate | $75 per hour (cost = $4,500) |
| Incidents avoided per year | 0.3 |
| Cost per incident | $12,000 |
| Maintenance saving | $3,000 per year |
| Discount rate | 10% |
| Horizon | 7 years |

## 6. Glossary

- **Code smell:** a sign of weak structure in code that still works (very long function, deep nesting, unnamed "magic" numbers).
- **Refactoring:** restructuring code without changing what it does.
- **Equivalence test:** running old and new code on the same inputs and comparing outputs.
- **Faulty refactoring:** a deliberately wrong change, used to check that the tests can detect mistakes.
- **Payback period:** time until the savings repay the cost.
- **NPV (net present value):** total future benefit converted to today's money (10% discount), minus the cost.
- **ROI here:** NPV divided by cost. **BCR:** present value of benefits divided by cost.
- **Break-even incidents per year:** the incident rate at which NPV equals zero. It is **negative** here, meaning the maintenance saving alone already repays the cost.

## 7. Detector rules

`detector.py` uses Python's `ast` module to count, per function: lines, maximum `if` nesting, number of `if` branches and numeric constants other than 0 and 1 (magic numbers). A smell is flagged when a limit is exceeded:

| Metric | Limit |
|---|---|
| Lines | more than 40 |
| Nesting depth | more than 3 |
| Branches | more than 10 |
| Magic numbers | more than 8 |

Limits are in `LIMITS` at the top of `detector.py` and can be changed.

## 8. Project structure

```text
BIS-EV-23-HS/
├── app.py            Streamlit dashboard
├── smelly.py         BEFORE: messy triage function
├── refactored.py     AFTER: same behaviour, rule tables
├── detector.py       ast-based smell detector
├── equivalence.py    10,000 seeded inputs + faulty variants
├── finance.py        payback, NPV, ROI, sensitivity, self-checks
├── requirements.txt  streamlit, pandas
└── README.md
```

Python cannot import file names that contain hyphens, so the files use plain names. The folder name carries the project code.

## 9. Run it online (free)

1. Push this folder to a public GitHub repository.
2. Open Streamlit Community Cloud (share.streamlit.io) and sign in with GitHub.
3. Choose **New app**, select the repository and set the main file to `app.py`.
4. Click **Deploy**. Live demo: `[ADD LINK HERE]`

## 10. Limitations

- Only one function was refactored.
- Inputs are random, so equivalence is strong evidence, not a formal proof.
- The faulty variants are three hand-made examples, not real historical bugs.
- Detector thresholds are teaching choices.
- All financial values are illustrative assumptions.
- The code under test is trusted, own code. The faulty-variant step runs modified source with `exec`, so never point it at untrusted code.

## 11. Reproducibility

The random generator is seeded (`seed=42`), so the same inputs and results appear on every run. Changing the number of inputs in the sidebar changes the sample but not the seed.