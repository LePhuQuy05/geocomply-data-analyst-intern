# GeoTech Account Takeover — Data Analyst Intern take-home

**Candidate:** Le Phu Quy  
**Public repository:** https://github.com/LePhuQuy05/geocomply-data-analyst-intern  
**Assignment:** Intern Case Study — Account Takeover at GeoTech (fictional data, used for recruiting)

This repository contains my complete response: the reconstructed data, tested Python
code for Parts 1 and 2, the required SQL query, the three-page write-up with the agent
flow diagram, and appendices with the full row-by-row evidence.

## Quick start

Requirements: **Python 3.11+** (tested on Python 3.14). Runtime code uses the
standard library; on Windows, Python’s `zoneinfo` needs the IANA `tzdata` package,
which is declared in `requirements.txt` (skipped automatically on Linux/macOS).
No API keys, network access, or data downloads are needed at runtime.

```bash
# 0. Windows only: install the tzdata package (no-op on Linux/macOS)
python -m pip install -r requirements.txt

# 1. Run the deterministic analysis (prints the evidence report)
python -m geofraud

# 2. Re-write the CSV evidence tables in outputs/
python -m geofraud --output-dir outputs

# 3. Run only the required shared-device SQL (SQLite)
python -m geofraud --sql

# 4. Run the test suite
python -m pytest -q

# 5. Optional: coverage and lint
python -m pip install -r requirements-dev.txt
python -m pytest --cov=geofraud --cov-report=term-missing
python -m ruff check geofraud tests
```

`pytest`, `pytest-cov` and `ruff` are optional developer tools
(`requirements-dev.txt`); the analysis itself has no third-party runtime
dependencies beyond `tzdata` on Windows.

### Try the interview's new-transaction test

`--data-dir` runs the same pipeline against a copy of the case tables, so a new
transaction can be tested live without editing the submitted `data/`:

```powershell
Copy-Item -Recurse data demo_data
Add-Content demo_data\transactions.csv "22,Thao,2020-09-19 20:45,9000000,Apple,38.897300,-77.037500,156.33.242.12,A8:20:66:58:8D:41"
python -m geofraud --data-dir demo_data
```

```bash
cp -r data demo_data
echo "22,Thao,2020-09-19 20:45,9000000,Apple,38.897300,-77.037500,156.33.242.12,A8:20:66:58:8D:41" >> demo_data/transactions.csv
python -m geofraud --data-dir demo_data
```

The new row is a Thao purchase on A8 at the White House coordinates; the report
shows A8 now has **7 transactions across 2 customers** and lists #22. If a new
IP/coordinate is not in the reference snapshots, Rule A is reported as
`not_evaluable`; add the row to `ip_intel.csv` / `location_reference.csv` to
evaluate country. New facts that are not columns (e.g. “A8 is a family tablet”)
require human judgment; the code does not pretend to encode them.

The three-page deliverable is [`writeup/SOLUTION.pdf`](writeup/SOLUTION.pdf); the
Markdown is its canonical source. To read the submission, start with:

1. [`writeup/SOLUTION.md`](writeup/SOLUTION.md) — answers to Parts 1–3, agent flow
   diagram, system prompt, tests/measures and AI-use note (3 pages when rendered).
2. [`writeup/APPENDIX_VERDICTS.md`](writeup/APPENDIX_VERDICTS.md) — all 21 verdicts,
   data-quality notes, the ranked link table, and calibration/baseline notes.
3. [`writeup/SOLUTION.pdf`](writeup/SOLUTION.pdf) — rendered three-page write-up.
4. [`writeup/AGENT_FLOW.svg`](writeup/AGENT_FLOW.svg) and
   [`writeup/system_prompt.txt`](writeup/system_prompt.txt) — agent diagram and
   prompt (257 words; also in the write-up).

## What is in the repository

```text
.
├── data/
│   ├── customers.csv              # 3 customers, from the PDF
│   ├── transactions.csv           # 21 transactions, from the PDF
│   ├── rules.csv                  # Part 2 rule table
│   ├── ip_intel.csv               # dated IP ownership/geo reference snapshot
│   ├── location_reference.csv     # dated reverse-geocoded coordinates + timezones
│   └── README.md                  # provenance and reconstruction notes
├── geofraud/
│   ├── models.py                  # immutable dataclasses
│   ├── loading.py                 # strict CSV boundary
│   ├── quality.py                 # invalid values / duplicate checks
│   ├── geo.py                     # haversine distance, implied speed, local time
│   ├── signals.py                 # Rule A/B, shared device/IP, card-testing signal
│   ├── metrics.py                 # precision/recall + review-capacity arithmetic
│   ├── queries.py                 # runs sql/shared_devices.sql in SQLite
│   ├── report.py                  # joins evidence, formats report, writes CSVs
│   └── __main__.py                # CLI entry point
├── sql/
│   └── shared_devices.sql         # devices used by more than one customer
├── tests/                         # 72 tests, 96% line coverage
├── outputs/                       # generated CSV evidence tables (committed)
├── writeup/
│   ├── SOLUTION.md                # 3-page write-up (canonical)
│   ├── SOLUTION.pdf               # rendered 3-page PDF
│   ├── APPENDIX_VERDICTS.md       # full verdict table + data/link evidence
│   ├── AGENT_FLOW.svg             # better agent flow diagram
│   └── system_prompt.txt          # 257-word system prompt
├── pyproject.toml                 # pytest/ruff/coverage config
├── requirements.txt               # Windows tzdata (for zoneinfo)
└── requirements-dev.txt           # optional test/coverage/lint tools
```

### What the code produces

`python -m geofraud` reports, from the source CSVs:

- **Data quality:** exactly two hard failures — #7 latitude `-92.253425` (outside
  `[-90, 90]`) and #9 IP `156.33.341.9` (octet `341 > 255`). It also reports
  location/quality flags without silently repairing values.
- **Travel:** haversine distance, elapsed hours and implied speed from each
  customer’s previous transaction. With a 900 km/h plausible-travel ceiling, #3
  (1,524 km/h), #9 (1,091 km/h) and #21 (1,169 km/h) exceed it. #9 and #21 follow
  fraudulent/fraud-suspicious locations and are **not** standalone fraud evidence;
  #21 is Lan’s legitimate coffee after the #20 fraud. #7/#8 have no usable speed
  because #7’s latitude is invalid.
- **Rule A:** IP country vs GPS country flags #2, #3, #4, #10, #13, #15; #6, #7 and
  #9 are not evaluable (ocean/invalid coordinates or invalid IP). #3’s IP is
  CloudFront anycast and its country is unstable across databases, so I do not
  rely on that flag (#3 rests on speed, device and context). The flag stays a
  literal snapshot comparison; report §3 prints a data-driven anycast caveat
  because the IP’s notes mention anycast.
- **Rule B:** with history before the current calendar day, only #20 is flagged;
  with a strict point-in-time baseline, none are flagged (the card-testing rows
  “warm” A8 before #20); a “not usual device and first seen within 24h”
  definition also flags only #20, and literal per-row first use flags none.
  “New device” is a product definition; see Appendix A4.
- **Shared devices (SQL and Python):** `A8:20:66:58:8D:41` is used by **2 customers,
  6 transactions** (#2, #8, #17, #18, #19, #20). No other device crosses customers.
- **Shared IP:** only `173.166.164.121` across customers (#4/#15) — a medium,
  unresolved link (the VPN is unverified).
- **Card-testing diagnostic:** Lan/A8, small #17–19 → big #20 within 30 minutes.
- **New signal implemented:** `shared_devices()` / `cross_account_device_flags()`
  flags a device seen on two or more distinct customers; `card_testing_alerts()`
  is a complementary diagnostic that groups by `(customer, device)`, so it flags
  Lan #17–19→#20 but not Thao #8. A cross-customer variant is the next
  extension; #8 is already caught by cross-account device and the 20:42 timing.
- **Part 2 metrics:** Rule A — 1,500 flags/day, 150 TP, 1,350 FP, 50 FN, precision
  10%, recall 75%, 5.0 review-days needed; Rule B — 250 flags/day, 90 TP, 160 FP,
  110 FN, precision 36%, recall 45%, 0.83 review-days needed. The write-up chooses
  **B only** as a human-review queue, with A in shadow mode.

`outputs/` contains the generated evidence tables (`part1_transaction_evidence.csv`,
`part1_quality_issues.csv`, `part1_shared_devices.csv`, `part1_shared_ips.csv`,
`part1_card_testing.csv`, `part2_rule_metrics.csv`, `sql_shared_devices.csv`).
They are regenerated by `python -m geofraud --output-dir outputs`.

### SQL query

[`sql/shared_devices.sql`](sql/shared_devices.sql) lists devices used by more than
one customer, with customer and transaction counts and IDs. `python -m geofraud --sql`
loads `data/transactions.csv` into an in-memory SQLite table
`transactions(transaction_id, customer, device_id)` and runs the file. To run it
yourself, load the CSV into a SQLite table named `transactions` with those columns
and execute the `.sql` file. Expected result:

```text
A8:20:66:58:8D:41 | customers=Thao,Lan (2) | transactions=2,8,17,18,19,20 (6)
```

## Key conclusions (short version)

- Overall: **12 fraud, 7 legit, 2 can't tell** (#9 ?65, #15 ?30 lean legit).
- Thao’s account was taken over: 8 fraud (#2–#8, #10), 1 legit (#1), 1 “can’t tell”
  (#9, invalid IP and mixed non-IP evidence; P(fraud) ~65%). Lan’s #17–20 are
  fraud: #17–19 card testing followed by the #20 Apple cash-out on device A8,
  even though she disputed only #20. Minh’s #11–14 are legit; #15 is “can’t tell”
  (lean legit): usual device, travel, a claimed VPN. Rule A’s #13/#15 flags are
  most likely false positives, but #15’s exact-IP tie to Thao #4 is unresolved.
- Thao and Lan are strongly linked through A8 (six transactions, two distinct
  accounts, overlapping 19 Sep window) and the DC/IP cluster. Minh is linked only
  through the unresolved exact IP shared with Thao #4 (medium, unresolved);
  that is explainable by the claimed VPN/NAT/proxy.
- The bank was right to flag and verify Minh; a freeze on Rule A alone was not
  justified — a hold/step-up was proportionate. If the VPN is confirmed, the
  freeze was an avoidable false positive; if the US IP ties to the A8 group,
  re-open #15 and the #4/#15 link.
- The AI summary gets #20’s fraud verdict right on the corrected evidence (96%),
  not the summary’s 98% or its reasoning: wrong local time (09:50 EDT, not
  8:50 PM), wrong IP (`.242.12`, not `.242.9`), contradicted device history (A8
  was seen on six transactions/two distinct accounts), unsupported “known VPN” and
  “history of chargebacks”, and a harmful “close the account” recommendation.
  The corrected evidence is stronger (cross-account device + card testing), but
  high-impact action still needs human approval; the agent spec sets
  `requires_human_approval: true` and never closes the account.

Full reasoning and caveats are in the write-up and appendix.

## Assumptions and limitations

- GPS is device-reported and can be spoofed; it is not treated as verified location.
- IP country/ASN/city and reverse-geocoded coordinates come from dated snapshots
  (`data/ip_intel.csv`, `data/location_reference.csv`; ipinfo.io, ARIN RDAP,
  BigDataCloud; checked 18 Dec 2026). They are approximate and may differ from
  September 2020. IP ownership/geolocation is a supporting signal, never sole proof.
  In particular, ARIN RDAP lists `156.33.0.0/16` under the United States Senate
  (AS3495); that is registry ownership, not evidence that the Senate was involved
  or that the address is a “known VPN”.
- The 900 km/h threshold is a stated plausible-commercial-travel ceiling; the
  write-up reports the sensitivity. Implied speed is computed from the previous
  transaction and is contaminated when that prior transaction’s location is
  fraudulent (#9 after #8, #21 after #20).
- Rule B is ambiguous about “new device”. Default: compare with the customer’s
  history before the current calendar day (daily-batch rule); on this data only
  #20 is flagged. Strict variant: compare with all prior transactions; then #20
  fails because A8 first appears at #17, and none are flagged. A “not usual
  device and first seen within 24h” definition also flags only #20; literal
  per-row first use flags none. Both implemented variants are tested and
  reported; see Appendix A4.
- “Confirmed fraud” from customer reports is biased: Thao did not identify rows,
  Lan disputed only #20, Minh has not complained of fraud (though his card was
  frozen). It is not ground truth. The
  write-up discusses selection bias and independent-label alternatives.
- Data errors are retained and flagged; they are not silently corrected. Row 1
  coordinates were reconstructed from wrapped PDF cells (`10.7721095`,
  `106.6982784`); see `data/README.md`.
- `writeup/SOLUTION.pdf` was rendered with internal tooling using Microsoft Edge
  from the Markdown; `writeup/SOLUTION.md` is the canonical source. The Markdown
  word count is larger than a typeset page count because it contains tables and the
  system-prompt block; the rendered PDF is 3 pages.

## Tests and checks

The suite has **72 tests** and **96% line coverage** (measured with
`pytest --cov=geofraud --cov-report=term-missing`). It includes unit tests for the
data-quality checks (invalid latitude, invalid IP, valid formats, duplicates,
boundaries), haversine/travel/edge cases, timezone conversion (#20 = 09:50 EDT),
Rule A/B + sensitivity, shared devices/IPs, card-testing bursts, Part 2 metrics and
capacity math, SQL output, CSV writing and the CLI. `ruff check` passes. The
agent prompt (`writeup/system_prompt.txt`, 257 words) matches §3.5 of the
write-up, which renders to exactly 3 pages.

```bash
python -m pytest -q
python -m pytest --cov=geofraud --cov-report=term-missing
python -m ruff check geofraud tests
```

## Submission checklist

- [x] README explaining how to run the code
- [x] Code for Parts 1 and 2, with unit tests for data-quality checks
- [x] Required SQL query (SQLite) and a runner
- [x] Write-up (Markdown + rendered 3-page PDF), full verdict appendix, agent flow diagram
- [x] System prompt (257 words; limit 300)
- [x] AI-use paragraph with a genuine disagreement
- [x] Assumptions stated explicitly; no API keys or other secrets
- [x] Incremental commit history (data → core analysis → signals/metrics/report → docs/outputs)
- [x] Public GitHub repository: https://github.com/LePhuQuy05/geocomply-data-analyst-intern

The AI-use note in `writeup/SOLUTION.md` is written in the first person and records
where I used an AI assistant and where I disagreed with it.
