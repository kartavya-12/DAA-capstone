@echo off
setlocal
title Mini-Courier Planner - CLI Viva Demo

where python >nul 2>nul
if %ERRORLEVEL% equ 0 (
    set PY_CMD=python
) else (
    if exist "C:\pinokio\bin\miniconda\python.exe" (
        set PY_CMD="C:\pinokio\bin\miniconda\python.exe"
    ) else (
        echo [ERROR] Python not found.
        pause
        exit /b 1
    )
)

%PY_CMD% main.py
pause
