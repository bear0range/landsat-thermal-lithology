"""Rebuild the survey example from the distributed summaries with Python 3.9+."""
import csv
import math
from pathlib import Path

DATA = Path(__file__).resolve().parent / "companion"


def records(filename):
    with (DATA / filename).open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if (row["country"], row["learner"], row["target"]) == ("AU", "GB", "S"):
                if row.get("removed", "all") == "all":
                    yield row


def require(condition, label):
    if not condition:
        raise ValueError(label)


def main():
    rows = list(records("replay.csv"))
    lookup = {(int(r["pct"]), r["rule"]): r for r in rows}
    require(len(lookup) == len(rows) == 8, "Expected four budgets and two rules")
    print("Table 6 | Australian sedimentary sites | LightGBM")
    print("Budget Rule   Visits    Random     D    FR     Perm      Gain")
    for pct in (1, 5, 10, 20):
        for rule in ("pooled", "quota"):
            r = lookup[pct, rule]
            perm = float(r["perm"])
            gain = int(r["FR"]) - perm
            require(abs(gain - float(r["gain"])) < 1e-10, "Inconsistent gain")
            print(f"{pct:>3}%   {rule:6} {int(r['B']):6d}  {float(r['random']):8.2f}"
                  f"  {int(r['D']):4d}  {int(r['FR']):4d}  {perm:7.2f}  {gain:+8.2f}")

    # Use paired frequencies before rounding. Each draw contributes one difference.
    hist = [r for r in records("paired_histogram.csv") if r["pct"] == "10"]
    freq = [(int(r["delta"]), int(r["count"])) for r in hist]
    n = sum(count for _, count in freq)
    require(n == 1024, "Unexpected number of paired draws")
    mean = sum(delta * count for delta, count in freq) / n
    ss = math.fsum(count * (delta - mean) ** 2 for delta, count in freq)
    se = math.sqrt(ss / (n * (n - 1)))
    pooled, quota = lookup[10, "pooled"], lookup[10, "quota"]
    budget = int(pooled["B"])
    require(budget == int(quota["B"]) == 774, "Visit budgets differ")
    require(abs(mean - (float(pooled["gain"]) - float(quota["gain"]))) < 1e-10,
            "Replayed gains disagree with the paired histogram")
    summary, = (r for r in records("paired_summary.csv") if r["pct"] == "10")
    for field, val in (("gap", mean), ("se", se), ("pp", 100 * mean / budget)):
        require(abs(float(summary[field]) - val) < 1e-10, field)
    overlap, = (r for r in records("overlap.csv")
                if r["pct"] == "10" and r["rule"] == "pooled")
    print(f"10% paired difference = {mean:.10f} hits ({100 * mean / budget:.6f} pp)")
    print(f"Monte Carlo standard error = {se:.8f} hits")
    print(f"Pooled lists share {overlap['FR_D_n']} visits, "
          f"including {overlap['FR_D_target']} sedimentary sites.")


if __name__ == "__main__":
    main()
