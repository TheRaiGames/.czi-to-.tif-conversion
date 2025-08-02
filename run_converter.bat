@echo off
setlocal enabledelayedexpansion

echo ========================================
echo CZI to TIF Converter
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

echo Python found: 
python --version
echo.

REM Check if pip is available
pip --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: pip is not available
    echo Please ensure pip is installed with Python
    echo.
    pause
    exit /b 1
)

REM Install/upgrade dependencies
echo Installing required packages...
echo This may take a few minutes on first run...
echo.
pip install -r requirements.txt --upgrade

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install required packages
    echo Please check your internet connection and try again
    echo You may need to run as administrator
    echo.
    pause
    exit /b 1
)

echo.
echo Dependencies installed successfully!
echo.
echo Starting CZI to TIF Converter...
echo.

REM Run the Python script
python czi_to_tif_converter.py

if errorlevel 1 (
    echo.
    echo The application encountered an error.
    echo Please check the error messages above.
)

echo.
echo Press any key to exit...
pause >nul