@echo off
title AI Portfolio - Dynamic Showcase
color 0A

echo.
echo  ╔══════════════════════════════════════════════════════════════╗
echo  ║                    🤖 AI Portfolio System                    ║
echo  ║                  Dynamic Project Showcase                    ║
echo  ╚══════════════════════════════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python is not installed or not in PATH
    echo    Please install Python 3.7+ and try again
    echo.
    pause
    exit /b 1
)

echo ✅ Python detected
echo.

REM Navigate to portfolio directory
cd /d "%~dp0"

echo 🔍 Scanning your projects...
python portfolio_scanner.py
if errorlevel 1 (
    echo ❌ Error running scanner
    pause
    exit /b 1
)

echo.
echo ✅ Portfolio data generated successfully!
echo.

echo 🚀 Starting portfolio server...
echo 📱 Your portfolio will open automatically in your browser
echo 🔄 Auto-updating every 30 seconds
echo ⏹️  Press Ctrl+C to stop the server
echo.
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo.

REM Start the server
python serve_portfolio.py

echo.
echo 👋 Portfolio server stopped
pause