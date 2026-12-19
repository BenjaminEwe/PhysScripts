@echo off
REM PhysScripts Documentation Server
REM Starts a local web server and opens the docs in your browser.

cd /d "%~dp0..\site"

echo Starting PhysScripts documentation server...
echo.
echo Opening http://localhost:8000 in your browser...
echo Press Ctrl+C to stop the server.
echo.

start "" http://localhost:8000
python -m http.server 8000

pause
