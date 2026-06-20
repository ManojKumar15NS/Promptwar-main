@echo off
title MindfulTrack Launcher
echo ===================================================
echo               Starting MindfulTrack                
echo ===================================================
echo Checking and installing Python dependencies...
python -m pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Failed to install dependencies. Please ensure Python is installed and added to PATH.
    pause
    exit /b %errorlevel%
)
echo.
echo Starting Streamlit server...
python -m streamlit run app.py --server.headless=true
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Failed to start Streamlit.
    pause
)
pause
