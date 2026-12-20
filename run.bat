@echo off
setlocal enabledelayedexpansion
cd /d "%~dp0"

set "PY="
if exist ".venv\Scripts\python.exe" (
    set "PY=.venv\Scripts\python.exe"
) else (
    where py >nul 2>&1 && set "PY=py -3.12"
)
if "%PY%"=="" (
    where python >nul 2>&1 && set "PY=python"
)
if "%PY%"=="" (
    echo [ERROR] Python 3.11+ not found. Install Python 3.12 and check "Add python.exe to PATH".
    pause
    exit /b 1
)

:menu
cls
echo ============================================
echo   market-intel-db  (2Y NSE DB & Dashboard)
echo ============================================
echo   Python: %PY%
echo.
echo   [1] Check setup / readiness checklist
echo   [2] Create .venv and install requirements
echo   [3] Validate database  (phase4_validate_db)
echo   [4] Rebuild HTML dashboard  (phase5_build_dashboard)
echo   [5] Open offline sector_study_dashboard.html
echo   [6] Run offline unit tests  (needs pytest)
echo   [0] Exit
echo.
set /p "CHOICE=Select option: "

if "%CHOICE%"=="1" (
    echo.
    %PY% check_setup.py
    pause
    goto menu
)
if "%CHOICE%"=="2" (
    echo.
    if not exist ".venv\Scripts\python.exe" (
        echo Creating .venv...
        %PY% -m venv .venv
    )
    ".venv\Scripts\python.exe" -m pip install --upgrade pip
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt pytest
    set "PY=.venv\Scripts\python.exe"
    pause
    goto menu
)
if "%CHOICE%"=="3" (
    echo.
    %PY% -m market_intel_db.phase4_validate_db
    pause
    goto menu
)
if "%CHOICE%"=="4" (
    echo.
    %PY% -m market_intel_db.phase5_build_dashboard
    pause
    goto menu
)
if "%CHOICE%"=="5" (
    if exist "market_intel_db\sector_study_dashboard.html" (
        start "" "market_intel_db\sector_study_dashboard.html"
    ) else (
        echo sector_study_dashboard.html not found yet.
        pause
    )
    goto menu
)
if "%CHOICE%"=="6" (
    echo.
    %PY% -m pytest -q
    pause
    goto menu
)
if "%CHOICE%"=="0" exit /b 0
goto menu
