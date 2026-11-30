@echo off
setlocal
title Mini-Courier Planner - Web Dashboard

:: Locate Python
where python >nul 2>nul
if %ERRORLEVEL% equ 0 (
    set PY_CMD=python
) else (
    if exist "C:\pinokio\bin\miniconda\python.exe" (
        set PY_CMD="C:\pinokio\bin\miniconda\python.exe"
    ) else (
        echo [ERROR] Python not found in PATH or standard location.
        pause
        exit /b 1
    )
)

echo =========================================================================
echo  MINI-COURIER PLANNER: DAA CAPSTONE WEB DASHBOARD
echo  K.R. Mangalam University
echo =========================================================================
echo Starting Flask Server at http://127.0.0.1:5000 ...
echo Press Ctrl+C in this terminal to stop the server.
echo =========================================================================

start "" "http://127.0.0.1:5000"
%PY_CMD% app.py

pause
