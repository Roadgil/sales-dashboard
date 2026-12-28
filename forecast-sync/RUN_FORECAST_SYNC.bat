@echo off
rem Optional env.local.bat (git-ignored) can set FORECAST_SYNC_PYTHON; defaults to python on PATH.
if exist "%~dp0env.local.bat" call "%~dp0env.local.bat"
if not defined FORECAST_SYNC_PYTHON set "FORECAST_SYNC_PYTHON=python"
"%FORECAST_SYNC_PYTHON%" "%~dp0run.py" >> "%~dp0run_log.txt" 2>&1
