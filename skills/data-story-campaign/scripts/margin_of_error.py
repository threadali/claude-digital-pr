"""Margin of error for a survey percentage, and a check that two groups really differ.

Standard library only.

  python margin_of_error.py --sample 1000 --percent 34
  python margin_of_error.py --sample 1000 --percent 34 --subgroup 120 --subgroup 85
  python margin_of_error.py --sample 480 --percent 41 --compare 29 520
"""
import argparse
import math
import sys

Z = {90: 1.6449, 95: 1.96, 99: 2.5758}


def margin(n, p, z, population=None):
    """Half width of the interval, in percentage points."""
    se = math.sqrt(p * (1 - p) / n)
    if population and population > n:
        se *= math.sqrt((population - n) / (population - 1))
    return z * se * 100


def phrase(pct):
    """A plain wording a journalist could print for this percentage."""
    table = [(10, "one in ten"), (20, "one in five"), (25, "a quarter"), (33.3, "a third"),
             (40, "two in five"), (50, "half"), (60, "three in five"), (66.7, "two thirds"),
             (75, "three quarters"), (80, "four in five"), (90, "nine in ten")]
    best = min(table, key=lambda t: abs(t[0] - pct))
    gap = pct - best[0]
    if abs(gap) < 1.5:
        return best[1]
    return ("just over " if gap > 0 else "almost ") + best[1] if abs(gap) <= 4 else f"{pct:.0f} percent"


def verdict(moe):
    if moe <= 3.5:
        return "Solid for a national headline."
    if moe <= 5:
        return "Fine for a headline. Round the figure and name the sample."
    if moe <= 10:
        return "Too loose for a precise figure. Use a rounded phrase and give the sample size."
    return "Too small to report as a finding. Call it an indication or leave it out."


def main():
    ap = argparse.ArgumentParser(description="Margin of error for a survey percentage.")
    ap.add_argument("--sample", type=int, required=True, help="people who answered the question")
    ap.add_argument("--percent", type=float, default=50.0, help="the percentage you want to report (default 50, the worst case)")
    ap.add_argument("--confidence", type=int, default=95, choices=sorted(Z), help="confidence level (default 95)")
    ap.add_argument("--population", type=int, help="size of the whole group, when it is small and known")
    ap.add_argument("--subgroup", type=int, action="append", default=[], help="size of a regional or segment cut (repeat for more)")
    ap.add_argument("--compare", nargs=2, type=float, metavar=("PERCENT", "SAMPLE"),
                    help="a second group to compare with, as its percentage and its sample size")
    a = ap.parse_args()

    if a.sample < 1 or not 0 <= a.percent <= 100:
        sys.exit("Sample must be 1 or more and percent must be between 0 and 100.")
    if any(s < 1 for s in a.subgroup):
        sys.exit("Each subgroup must be 1 or more.")

    z, p = Z[a.confidence], a.percent / 100
    moe = margin(a.sample, p, z, a.population)
    lo, hi = max(0.0, a.percent - moe), min(100.0, a.percent + moe)
    print(f"Sample                     {a.sample:,}")
    print(f"Reported figure            {a.percent:.1f}%")
    print(f"Margin of error            plus or minus {moe:.1f} points at {a.confidence}% confidence")
    print(f"Likely true range          {lo:.1f}% to {hi:.1f}%")
    print(f"Plain wording              {phrase(a.percent)}")
    print(f"Verdict                    {verdict(moe)}")
    if a.sample * p < 10 or a.sample * (1 - p) < 10:
        print("Warning                    Fewer than 10 answers on one side. The range above is rough.")

    for s in a.subgroup:
        m = margin(s, p, z)
        print(f"Cut of {s:<6,}              plus or minus {m:.1f} points. {verdict(m)}")

    if a.compare:
        p2, n2 = a.compare[0] / 100, int(a.compare[1])
        if n2 < 1 or not 0 <= p2 <= 1:
            sys.exit("The comparison needs a percent between 0 and 100 and a sample of 1 or more.")
        pooled = (p * a.sample + p2 * n2) / (a.sample + n2)
        se = math.sqrt(pooled * (1 - pooled) * (1 / a.sample + 1 / n2))
        diff = (p - p2) * 100
        if se == 0:
            print("Comparison                 The two groups gave the same answer. There is no difference to report.")
            return
        zscore = (p - p2) / se
        pval = math.erfc(abs(zscore) / math.sqrt(2))
        print(f"Second group               {a.compare[0]:.1f}% of {n2:,}")
        print(f"Difference                 {diff:+.1f} points (z {zscore:.2f}, p {pval:.4f})")
        if pval < 0.05:
            print("Comparison verdict         A real difference at 95% confidence. You can say one group is more likely.")
        else:
            print("Comparison verdict         Not a clear difference. Do not write that one group is more likely.")


if __name__ == "__main__":
    main()
