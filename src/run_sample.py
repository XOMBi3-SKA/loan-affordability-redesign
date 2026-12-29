"""Run the redesigned check on the public credit scoring sample.

Put CreditScoring.csv in data/raw first (see the README), then run:
    python src/run_sample.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from affordability import ASK, CLEAR, SHORT, assess, monthly_repayment

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "CreditScoring.csv"
MISSING = 99999999        # how the file marks a missing amount
ANNUAL_RATE = 0.12        # assumption: the file has no interest rate
DEBT_SHARE = 0.01         # assumption: 1% of existing debt is repaid each month
GROUPS = [CLEAR, ASK, SHORT]


def check_row(row, annual_rate=ANNUAL_RATE, debt_share=DEBT_SHARE):
    flags = []
    income, debt = row.Income, row.Debt
    if income == MISSING or income == 0:
        return "Ask more", ["Income is missing"]
    if debt == MISSING:
        return "Ask more", ["Debt is missing"]
    if row.Records == 2:
        flags.append("Existing credit record")
    fixed_job = row.Job == 1
    if not fixed_job:
        flags.append("Income is not from a fixed job")
    result = assess(
        steady_income=income if fixed_job else 0,
        uneven_income=0 if fixed_job else income,
        expenses=row.Expenses,
        debt_payments=debt * debt_share,
        repayment=monthly_repayment(row.Amount, row.Time, annual_rate),
        flags=flags,
    )
    return result.outcome, result.flags


def run(data, **settings):
    checked = [check_row(r, **settings) for r in data.itertuples()]
    out = data.copy()
    out["outcome"] = [c[0] for c in checked]
    out["flags"] = [c[1] for c in checked]
    return out


def summarise(out):
    s = out.groupby("outcome").agg(
        applications=("Status", "size"),
        repaid_badly=("Status", lambda x: (x == 2).sum()),
    ).reindex(GROUPS)
    s["share_of_all"] = (s.applications / len(out) * 100).round(1)
    s["bad_rate"] = (s.repaid_badly / s.applications * 100).round(1)
    return s


def chart(s, path):
    ink, grey, green = "#04140d", "#52605a", "#00593a"
    plt.rcParams.update({"font.size": 11, "text.color": ink})
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.4), sharey=True)
    names = GROUPS[::-1]
    for ax, col, title, fmt in [
        (axes[0], "applications", "Applications in each group", "{:,.0f}"),
        (axes[1], "bad_rate", "Marked as bad credit in the file (%)", "{:.1f}%"),
    ]:
        vals = s.loc[names, col]
        ax.barh(names, vals, height=0.5, color=green)
        for i, v in enumerate(vals):
            ax.text(v + vals.max() * 0.02, i, fmt.format(v), va="center")
        ax.set_title(title, loc="left", fontsize=12, fontweight="bold")
        ax.set_xlim(0, vals.max() * 1.18)
        ax.xaxis.set_visible(False)
        ax.tick_params(axis="y", length=0, colors=ink)
        for side in ("top", "right", "bottom"):
            ax.spines[side].set_visible(False)
        ax.spines["left"].set_color("#c9d1cc")
    fig.text(0.01, 0.01, "Public overseas sample from Kaggle. These are not New Zealand "
             "customers and this is not a test of a real lender.", fontsize=9, color=grey)
    fig.tight_layout(rect=(0, 0.06, 1, 1), w_pad=3)
    fig.savefig(path, dpi=160, facecolor="white")


if __name__ == "__main__":
    raw = pd.read_csv(RAW)
    data = raw[raw.Status.isin([1, 2])]      # one row has no result recorded
    out = run(data)
    summary = summarise(out)
    print(f"{len(raw):,} rows in the file, {len(data):,} used\n")
    print(summary.to_string(), "\n")
    print("Flags raised (one application can have several):")
    asked = out[out.outcome == ASK]
    print(asked["flags"].explode().value_counts().to_string(), "\n")
    print("Same check with other assumptions:")
    for rate, share in [(0.08, 0.01), (0.12, 0.01), (0.18, 0.01), (0.12, 0.03)]:
        t = summarise(run(data, annual_rate=rate, debt_share=share))
        print(f"  interest {rate:.0%}, debt repaid {share:.0%} a month: "
              + ", ".join(f"{g} {t.applications[g]:,} ({t.bad_rate[g]}% bad)" for g in GROUPS))
    chart(summary, ROOT / "docs" / "img" / "sample_results.png")
