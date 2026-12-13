@echo off
setlocal
cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" -m cheethos %*
  exit /b %ERRORLEVEL%
)

if exist "venv\Scripts\python.exe" (
  "venv\Scripts\python.exe" -m cheethos %*
  exit /b %ERRORLEVEL%
)

where py >nul 2>nul
if %ERRORLEVEL%==0 (
  py -3 -m cheethos %*
  exit /b %ERRORLEVEL%
)

python -m cheethos %*
exit /b %ERRORLEVEL%
