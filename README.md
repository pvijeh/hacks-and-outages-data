# hacks-and-outages-data

Public datasets, source registry, and verification script behind [petervijeh.com/projects/hacks-and-outages](https://petervijeh.com/projects/hacks-and-outages).

## Files

- `data/breaches_and_ic3_2016_2026.csv` — ITRC US data compromises (2016–2025 full year; Q1–Q3 2026 YTD) and FBI IC3 cybercrime losses (2016–2025).
- `data/cve_counts_2016_2026.csv` — Annual published CVE totals (2016–2025) and monthly 2026 counts from the CIRCL CVE.org API (through Dec 20, 2026).
- `data/uptime_outage_frequency_2020_2025.csv` — Uptime Institute share of operators reporting an impactful outage in the prior three years (2020–2025).
- `data/major_outages_and_critical_infra_2024_2026.csv` — Major cloud, endpoint, and critical-infrastructure outages and cyberattacks cited in the article.
- `data/ai_model_releases.csv` — AI model release dates plotted as context markers on the hero chart.
- `data/sources.json` — Primary source links.
- `scripts/verify_series.py` — Standalone Python script (standard library only) that recomputes every headline multiple.

## Reproducing the headline figures

```bash
python3 scripts/verify_series.py
```

## Caveats

- Expanded US state breach-notification laws inflate ITRC compromise counts over time.
- FBI IC3 figures reflect voluntary victim complaints and undercount unreported cybercrime.
- Private cloud/enterprise outages and wartime cyber operations are systematically under-reported.
- AI model release markers on the hero chart provide timeline context and do not assert causation.
