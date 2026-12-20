"""Zero-dependency readiness checklist for market-intel-db (never prints secret values)."""
from __future__ import annotations

import importlib.metadata
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
REQUIRED_ENV = ("FRED_API_KEY", "MARKET_INTEL_SPREADSHEET_ID")
OPTIONAL_ENV = ("MARKET_INTEL_STAGING_DIR",)
PLACEHOLDER_PREFIXES = ("your_", "paste_", "changeme", "<", "todo")


def _parse_env(path: Path) -> dict[str, str]:
    vals: dict[str, str] = {}
    if not path.is_file():
        return vals
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        vals[k.strip()] = v.strip().strip('"').strip("'")
    return vals


def _is_real_value(val: str) -> bool:
    low = val.strip().lower()
    if not low:
        return False
    return not any(low.startswith(p) for p in PLACEHOLDER_PREFIXES)


def _req_names(req_path: Path) -> list[str]:
    names: list[str] = []
    if not req_path.is_file():
        return names
    for raw in req_path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        base = line.split(";", 1)[0].strip()
        match = re.match(r"^[A-Za-z0-9_.\-]+", base)
        if match:
            names.append(match.group(0))
    return names


def main() -> int:
    print("=== market-intel-db Setup Checklist (Python-only, read-only) ===\n")
    fixes: list[str] = []

    py_ok = sys.version_info >= (3, 11)
    print(f"[{'OK' if py_ok else 'MISSING'}] Python version: {sys.version.split()[0]} (need >= 3.11)")
    if not py_ok:
        fixes.append("Install Python 3.11 or 3.12 (64-bit).")

    venv_py = ROOT / ".venv" / "Scripts" / "python.exe"
    print(f"[{'OK' if venv_py.is_file() else 'OPTIONAL'}] Local .venv: {'found' if venv_py.is_file() else 'not created yet'}")

    dash_html = ROOT / "market_intel_db" / "sector_study_dashboard.html"
    print(f"[{'OK' if dash_html.is_file() else 'OPTIONAL'}] Offline HTML dashboard: {'present' if dash_html.is_file() else 'not built yet'}")

    print("\n-- Python Packages (requirements.txt) --")
    missing_pkgs: list[str] = []
    for pkg in _req_names(ROOT / "requirements.txt"):
        try:
            ver = importlib.metadata.version(pkg)
            print(f"[OK] {pkg} ({ver})")
        except importlib.metadata.PackageNotFoundError:
            print(f"[MISSING] {pkg}")
            missing_pkgs.append(pkg)
    if missing_pkgs:
        fixes.append("Install packages: run.bat -> [2], or: pip install -r requirements.txt")

    try:
        pt_ver = importlib.metadata.version("pytest")
        print(f"[OK] pytest ({pt_ver}) [for offline unit tests]")
    except importlib.metadata.PackageNotFoundError:
        print("[OPTIONAL] pytest (install only to run unit tests: pip install pytest)")

    print("\n-- Environment Variables (.env; values are NEVER printed) --")
    env_file = ROOT / ".env"
    print(f"[{'OK' if env_file.is_file() else 'MISSING'}] .env file: {'found' if env_file.is_file() else 'not found (copy .env.example to .env)'}")
    if not env_file.is_file():
        fixes.append("Copy .env.example to .env and fill in FRED_API_KEY + MARKET_INTEL_SPREADSHEET_ID for live sync.")
    env_vals = {**_parse_env(env_file), **{k: v for k, v in os.environ.items() if v}}

    missing_env: list[str] = []
    for key in REQUIRED_ENV:
        val = env_vals.get(key, "")
        if _is_real_value(val):
            print(f"[OK] {key} (set)")
        else:
            status = "placeholder" if val else "missing"
            print(f"[MISSING] {key} ({status}; required for live Sheets/FRED sync)")
            missing_env.append(key)
    for key in OPTIONAL_ENV:
        val = env_vals.get(key, "")
        print(f"[{'OK' if _is_real_value(val) else 'OPTIONAL'}] {key} ({'set' if _is_real_value(val) else 'defaults to _staging/'})")
    if missing_env:
        fixes.append(f"Set in .env for live runs: {', '.join(missing_env)}")

    print("\n-- External Prerequisites (manual check, no network call made) --")
    print("[MANUAL CHECK] Google Sheets access / Apps Script (Code.gs) required only for live Sheet sync.")
    print("[INFO] Node.js is NOT required to run Python pipelines or open sector_study_dashboard.html in a browser.")

    print("\n-- Summary --")
    if not fixes:
        print("Ready for live and offline use.")
    else:
        print("Items to complete when you are ready:")
        for i, f in enumerate(fixes, 1):
            print(f"  {i}. {f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
