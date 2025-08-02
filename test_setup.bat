@echo off
setlocal enabledelayedexpansion

echo ========================================
echo CZI to TIF Converter - Setup Test
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7 or later from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo Running setup test...
echo.

REM Run the test script
python test_setup.py

echo.
echo Test completed.
pause