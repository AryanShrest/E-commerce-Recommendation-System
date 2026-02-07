@echo off
echo ====================================
echo E-Commerce Recommendation System
echo Virtual Environment Setup (Windows)
echo ====================================
echo.

echo [1/4] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    echo Make sure Python is installed and added to PATH
    pause
    exit /b 1
)
echo ✓ Virtual environment created
echo.

echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)
echo ✓ Virtual environment activated
echo.

echo [3/4] Upgrading pip...
python -m pip install --upgrade pip
echo ✓ Pip upgraded
echo.

echo [4/4] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo ✓ Dependencies installed
echo.

echo ====================================
echo Setup Complete! ✓
echo ====================================
echo.
echo Next steps:
echo   1. Virtual environment is now active
echo   2. Run: python data_generator.py (to generate data)
echo   3. Run: python gui_app.py (to start the application)
echo.
echo To activate virtual environment later:
echo   venv\Scripts\activate
echo.
pause
