# RUN Guide — `market-intel-db`

**Output / Purpose:** 2-year NSE + Global Market Intelligence 7-tab Google Sheets database (`496` sessions, `11` sectors, `178` stocks), 2-layer corporate-action adjuster, QA validator, and offline `sector_study_dashboard.html`. **Zero dependencies** on any other repo. Python only (no Node.js).

## Quick Start (Humans & AI Agents)

1. **Check readiness first** *(zero installs needed, never prints secrets)*:
   ```powershell
   py -3.12 check_setup.py
   ```
   *(Or double-click `run.bat` and press `1`.)*

2. **Install dependencies (when ready):**
   ```powershell
   py -3.12 -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt pytest
   ```

3. **Configure credentials (for live Sheets / FRED sync only):**
   - Copy `.env.example` to `.env`.
   - Required for live sync: `FRED_API_KEY`, `MARKET_INTEL_SPREADSHEET_ID`.
   - Optional: `MARKET_INTEL_STAGING_DIR` (defaults to `_staging/`).
   - Missing keys only affect live sync—unit tests and viewing the existing `sector_study_dashboard.html` work offline.

## Exact Run Commands

- **Open offline HTML dashboard:** Double-click `market_intel_db\sector_study_dashboard.html` (or `run.bat` → `5`).
- **Offline unit tests:** `.\.venv\Scripts\python.exe -m pytest -q`
- **Cross-tab QA validation:** `.\.venv\Scripts\python.exe -m market_intel_db.phase4_validate_db`
- **Rebuild HTML dashboard:** `.\.venv\Scripts\python.exe -m market_intel_db.phase5_build_dashboard`
- **Backfill Google Sheets (needs `.env`):** `.\.venv\Scripts\python.exe -m market_intel_db.sync_sheets init-and-backfill --start 2025-12-09 --end 2026-12-09`

## Safety Notes
- Node.js is **not** required (skip optional `node --check` checks if Node isn't installed).
- Never commit `.env` or `_staging/` (already listed in `.gitignore`).
