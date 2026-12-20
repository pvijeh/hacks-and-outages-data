#!/usr/bin/env python3
"""Recompute headline ratios and totals for petervijeh.com/projects/hacks-and-outages."""

import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load_csv(name: str):
    with (DATA / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    breaches = load_csv("breaches_and_ic3_2016_2026.csv")
    cves = load_csv("cve_counts_2016_2026.csv")
    uptime = load_csv("uptime_outage_frequency_2020_2025.csv")

    b_2016 = int(breaches[0]["itrc_us_compromises"])
    b_2025 = int(next(r for r in breaches if r["year"] == "2025")["itrc_us_compromises"])
    b_2026_ytd = int(next(r for r in breaches if r["year"] == "2026")["itrc_us_compromises"])
    ic3_2016 = float(breaches[0]["fbi_ic3_losses_usd_billions"])
    ic3_2025 = float(next(r for r in breaches if r["year"] == "2025")["fbi_ic3_losses_usd_billions"])

    cve_2016 = int(cves[0]["published_cves"])
    cve_2026_months = [r for r in cves if r["period"].startswith("2026-")]
    cve_2026_ytd = sum(int(r["published_cves"]) for r in cve_2026_months)
    cve_nov_2026 = int(next(r for r in cves if r["period"] == "2026-11")["published_cves"])

    u_2020 = int(uptime[0]["operators_reporting_impactful_outage_pct"])
    u_2025 = int(uptime[-1]["operators_reporting_impactful_outage_pct"])

    print(f"ITRC US compromises: {b_2016} (2016) -> {b_2025} (2025, {b_2025 / b_2016:.2f}x); Q1-Q3 2026 YTD = {b_2026_ytd}")
    print(f"ITRC Q3 2026 annualized pace (1,266 * 4): {1266 * 4} ({(1266 * 4) / b_2016:.2f}x vs 2016)")
    print(f"FBI IC3 losses: ${ic3_2016:.2f}B (2016) -> ${ic3_2025:.2f}B (2025, {ic3_2025 / ic3_2016:.2f}x)")
    print(f"Published CVEs 2026 YTD (Jan-Dec 20): {cve_2026_ytd:,}")
    print(f"Published CVEs Nov 2026 monthly pace: {cve_nov_2026:,}/mo ({(cve_nov_2026 * 12) / cve_2016:.2f}x vs 2016)")
    print(f"Uptime per-site outage frequency: {u_2020}% (2020) -> {u_2025}% (2025, {u_2025 / u_2020:.2f}x)")


if __name__ == "__main__":
    main()
