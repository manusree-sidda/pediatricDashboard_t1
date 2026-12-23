"""Makes the demo data for the dashboards.

Every patient is invented with a random number generator. Nothing here is
copied from, or calculated from, real patient records. Dates are shown as
days since birth instead of calendar dates.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(2027)
N = 60


def pick(options, p=None):
    return options[rng.choice(len(options), p=p)]


rows = []
for i in range(1, N + 1):
    surgery = int(rng.integers(4, 90))
    discharge = surgery + int(rng.integers(12, 75))
    after = lambda: f"Day {int(rng.integers(surgery + 1, discharge))}"
    birth_wt = round(float(np.clip(rng.normal(3.0, 0.5), 1.8, 4.2)), 2)
    surg_wt = round(birth_wt + surgery * float(rng.uniform(0.008, 0.028)), 2)
    bypass = int(rng.integers(45, 150)) if rng.random() < 0.6 else 0
    r = {
        "PatID": f"Demo {i:03d}",
        "Gender": int(rng.integers(0, 2)),
        "Premature": int(rng.random() < 0.25),
        "Race": int(rng.integers(1, 5)),
        "Ethnicity": int(rng.integers(0, 2)),
        "DOB": "Day 0",
        "AgeAtSurgeryDays": surgery,
        "AgeAtSurgeryMonths": round(surgery / 30.4, 1),
        "CardSurgDt": f"Day {surgery}",
        "End of Interstage/BTTS Period/Admission": f"Day {discharge}",
        "BirthWtKg": birth_wt,
        "SurgWtKg": surg_wt,
        "Shunt Size": pick([3.0, 3.5, 4.0], [0.25, 0.5, 0.25]),
        "CPBTm": bypass,
        "XClampTm": int(bypass * rng.uniform(0.2, 0.5)) if rng.random() < 0.4 else 0,
        "DHCATm": int(rng.integers(5, 30)) if bypass and rng.random() < 0.15 else 0,
        "ProcName34": pick(["Shunt, systemic to pulmonary (demo)", "Shunt, central (demo)"]),
        "Cardiac Anatomy Notes": pick(["Demo note A", "Demo note B", "Demo note C"]),
        "SH Notes": "Demo note" if rng.random() < 0.15 else None,
        "SyndromeTerm": pick(["No syndromic abnormality identified", "Fetal drug exposure",
                              "Example syndrome"], [0.7, 0.1, 0.2]),
        "CompUTI": int(rng.random() < 0.08),
        "CompWoundInf": int(rng.random() < 0.05),
        "Concurrent TAPVR Repair": int(rng.random() < 0.07),
    }
    for flag, when, chance in [
        ("CompCardArrest", "CardArrestDtTm", 0.12), ("CompLCOS2", "CompLCOSDtTime", 0.12),
        ("CompReopBleed", "CompReopBleedDtTm", 0.12), ("CompChyloIntv", "CompChyloIntvDtTm", 0.08),
        ("CompSepsis", "CompSepsisDt", 0.12), ("CompSupWoundInf", "CompSupWoundInfDt", 0.07),
        ("CompCLABSI", "CompCLABSIDt", 0.08), ("CompStroke", "StrokeDtTm", 0.05),
        ("CompIVH", "CompIVHDtTm", 0.06), ("CompNECBell", "NECbellDt", 0.06),
        ("MechCircSupp", "MechCircSuppInitDtTm", 0.08),
    ]:
        r[flag] = int(rng.random() < chance)
        r[when] = after() if r[flag] else None
    r["StrokeHemorrhage"] = int(r["CompStroke"] and rng.random() < 0.3)
    r["MechCircSuppType"] = "Example type" if r["MechCircSupp"] else None
    r["MechCircSuppReason"] = "Example reason" if r["MechCircSupp"] else None
    r["ChromAb"] = int(rng.random() < 0.15)
    r["ChromAbTerm"] = "Example chromosomal abnormality" if r["ChromAb"] else "No chromosomal abnormality identified"
    for k in range(1, 6):
        r[f"NCAA{k}"] = "Example abnormality" if k == 1 and rng.random() < 0.2 else None
    rows.append(r)

pd.DataFrame(rows).to_csv("synthetic_patients.csv", index=False)
print(f"Wrote {N} made-up patients")
