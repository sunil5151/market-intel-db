# Market Intelligence Database (`market-intel-db`) — V1

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sunil5151/market-intel-db/blob/main/validate_sheet_colab.ipynb)

> **A clean, free, 2-year NSE & Global Market Intelligence Database — verified and inspectable in one click with Google Colab.**

---

## Aim & Result

- **Aim:** Build a reliable, free, reproducible **2-year End-of-Day (EOD) market database** across global macro indicators, Indian indices, `11` NSE sectors, and `178` constituent stocks—without fragile live spreadsheet formulas or unadjusted stock splits/demergers.
- **Result:** A **7-tab verified Google Sheet** (`2024-12-09` to `2026-12-08`, `87,565` stock-day rows) paired with a **100% read-only Google Colab validator** that anyone can run in seconds with zero local setup.

---

## The V1 Story

Earlier, this project was cluttered with local scripts, CLI dependencies, API setup, and heavy overhead. For **V1**, I stripped away the friction and focused on making the entry point **dead simple**:

- One **Google Colab** notebook.
- One **verified database** (live view-only Google Sheet + offline `.xlsx` snapshot included in this repo).
- Click **Run all** — no installs, no credential files, no setup headaches.

This is a **V1 public release**, and I want to keep improving it together with the community. Issues, feedback, and ideas for V2 are warmly welcome!

---

## Quickstart (3 Steps, Zero Setup)

1. **Open in Colab:** Click the **Open In Colab** badge above (or open [`validate_sheet_colab.ipynb`](validate_sheet_colab.ipynb)).
2. **Run all cells:** Click **Runtime → Run all** (or `Shift + Enter` step by step). The notebook is **100% read-only** (`spreadsheets.readonly` scope) and comes pre-configured with the V1 Sheet ID.
3. **Explore the Data:**
   - **Live Google Sheet (read-only viewer):** [Market Intelligence Database](https://docs.google.com/spreadsheets/d/1tWQWKNEG6-KvFE7Qv3X4WEHWsXsj5n9nwHzHKcrJTyg/edit?gid=0#gid=0) *(make sure General access is set to "Anyone with the link → Viewer" when sharing)*
   - **Offline Excel Snapshot (in this repo):** [`data/Market_Intelligence_Database_V1.xlsx`](data/Market_Intelligence_Database_V1.xlsx) (`7.35 MB`, includes `Validation_Summary` tab)

---

## Current V1 Verified Status

Every tab passed the automated Colab & QA validation gate with **`0` duplicates** and **`0` formula errors** (`Validation_Summary` snapshot):

| Tab | Status | Rows | Date / Week Range | Duplicates | Formula Errors | Notes |
|---|---|---|---|---:|---:|---|
| `Global_Daily` | **PASS** | `501` | `2024-12-09` → `2026-12-08` | `0` | `0` | DXY, US10Y, S&P 500, Nasdaq, Brent, Gold, US VIX, Fed Funds |
| `India_Daily` | **PASS** | `496` | `2024-12-09` → `2026-12-08` | `0` | `0` | NIFTY 50, BANKNIFTY, USD/INR, IN10Y, FII/DII, India VIX, A/D |
| `Sector_Daily` | **PASS** | `496` | `2024-12-09` → `2026-12-08` | `0` | `0` | Daily closes across `11` NSE sectors |
| `Weekly_Summary` | **PASS** | `104` | `2024-W50` → `2026-W49` | `0` | `0` | Dynamic weekly highs/lows/returns |
| `Sector_Composition` | **PASS** | `183` | — | `0` | `0` | `178` unique symbols across `11` sectors |
| `Sector_OHLC` | **PASS** | `5,952` | `2024-12-09` → `2026-12-08` | `0` | `0` | Open/High/Low/Close, Volume & Turnover (Cr) |
| `Stock_Daily` | **PASS** | `87,565` | `2024-12-09` → `2026-12-08` | `0` | `0` | 2-layer corporate-action adjusted NSE Bhavcopy |

---

## What NOT To Expect in V1 (Honest Limitations)

- **EOD Research Only:** Not intraday ticks and not buy/sell trade signals.
- **No Historical Index Weights:** Free NSE/`niftyindices.com` feeds do not provide point-in-time historical constituent weights (`Weight_Status` is marked `UNAVAILABLE_FREE_SOURCE`).
- **Sparse Historical FII/DII & India 10Y:** Dates without a free official archive are left as `NA` instead of guessed.

---

## What's Inside This Repo

- [`validate_sheet_colab.ipynb`](validate_sheet_colab.ipynb) — Primary **V1 entry point** (read-only Google Colab validator).
- [`data/Market_Intelligence_Database_V1.xlsx`](data/Market_Intelligence_Database_V1.xlsx) — Verified V1 database snapshot (all 7 data tabs + `Validation_Summary`).
- [`market_intel_db/`](market_intel_db/) — Full ETL, corporate-action adjuster, QA validator, Apps Script (`Code.gs`), and HTML dashboard generator source code.
- [`RUN.md`](RUN.md) — Optional local setup guide for contributors who want to run the Python pipeline locally.

---

## Roadmap (Let's Build V2 Together)

- Community feedback on missing checks, metrics, or sectors.
- Deeper sector rotation & relative-strength Colab notebooks on top of the V1 database.
- Easier automated daily refresh workflow.
