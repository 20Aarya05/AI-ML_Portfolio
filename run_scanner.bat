@echo off
echo Starting AI Portfolio Scanner...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.7+ and try again
    pause
    exit /b 1
)

REM Navigate to portfolio directory
cd /d "%~dp0"

REM Run the scanner
echo Scanning project directories...
python portfolio_scanner.py

echo.
echo Portfolio scan complete!
echo Open index.html in your browser to view the portfolio.
echo.

REM Ask if user wants to watch for changes
set /p watch="Do you want to watch for changes? (y/n): "
if /i "%watch%"=="y" (
    echo.
    echo Watching for changes... Press Ctrl+C to stop.
    python portfolio_scanner.py --watch
)

pause