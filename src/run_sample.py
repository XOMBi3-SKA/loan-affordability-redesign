"""Run the redesigned check on the public credit scoring sample.

Put CreditScoring.csv in data/raw first (see the README), then run:
    python src/run_sample.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyBboxPatch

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


def chart(s, path, overall):
    """Draw the results: how the sample splits, then the bad credit share."""
    ink, grey, track = "#1B2A33", "#5B6B75", "#EDF1F3"
    colours = {CLEAR: "#1E8A5F", ASK: "#E0A020", SHORT: "#CC4B37"}
    notes = {CLEAR: "Money left, no open flags", ASK: "At least one open flag",
             SHORT: "Income does not cover it"}
    plt.rcParams["font.sans-serif"] = ["Inter", "Arial", *plt.rcParams["font.sans-serif"]]
    fig, ax = plt.subplots(figsize=(11, 6.6))
    ax.set_xlim(0, 110)
    ax.set_ylim(66, 0)
    ax.axis("off")

    def text(x, y, words, size, colour=ink, **kw):
        ax.text(x, y, words, fontsize=size, color=colour,
                **{"va": "center", "ha": "left", **kw})

    def bar(x, y, width, height, colour):
        ax.add_patch(FancyBboxPatch((x, y), width, height, linewidth=0, facecolor=colour,
                                    boxstyle="round,pad=0,rounding_size=0.8"))

    text(0, 3, "Clear applications had far fewer bad credit marks", 21, weight="bold")
    text(0, 8, f"{int(s.applications.sum()):,} applications from a public overseas sample, "
               "sorted by the redesigned check", 13, grey)

    text(0, 15, "How the applications split", 13, weight="bold")
    x, gap = 0, 0.5
    for g in GROUPS:
        w = s.share_of_all[g] / s.share_of_all.sum() * (110 - 2 * gap)
        bar(x, 17.5, w, 7, colours[g])
        text(x + w / 2, 21, f"{s.share_of_all[g]:.1f}%", 15,
             ink if g == ASK else "white", weight="bold", ha="center")
        x += w + gap

    text(0, 31, "Share marked as bad credit in the file", 13, weight="bold")
    left, scale = 34, 62 / 50                     # bars run from 0% to 50%
    for i, g in enumerate(GROUPS):
        y = 36 + i * 8.5
        bar(0, y + 0.6, 1.4, 4.8, colours[g])
        text(3, y + 1.7, g, 14, weight="bold")
        text(3, y + 4.6, notes[g], 10.5, grey)
        bar(left, y + 0.5, 62, 5, track)
        bar(left, y + 0.5, s.bad_rate[g] * scale, 5, colours[g])
        text(98, y + 3, f"{s.bad_rate[g]:.1f}%", 19, weight="bold")
    avg = left + overall * scale
    ax.plot([avg, avg], [35, 60], color=ink, lw=1.4, ls=(0, (3, 2)))
    text(avg, 33.3, f"Whole sample {overall:.1f}%", 11, ha="center")
    text(0, 64.5, "These are not New Zealand customers, and this is not a test of a real lender.",
         10.5, grey)
    fig.subplots_adjust(left=0.03, right=0.97, top=0.98, bottom=0.02)
    fig.savefig(path, dpi=170, facecolor="white")
    plt.close(fig)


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
    overall = (data.Status == 2).mean() * 100
    chart(summary, ROOT / "docs" / "img" / "sample_results.png", overall)
