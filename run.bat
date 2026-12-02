@echo off
title AI STUDY PLANNER
cls
echo ===================================================
echo             AI STUDY PLANNER CHATBOT
echo ===================================================
echo.
echo Checking Python installation...
python --version
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH.
    echo Please install Python 3.8+ and try again.
    pause
    exit /b
)

echo.
echo Installing requirements (if not already installed)...
python -m pip install -r requirements.txt

echo.
echo Starting AI STUDY PLANNER...
echo.
echo Open your browser and visit:
echo    http://127.0.0.1:5000
echo.
echo Press Ctrl+C in this window to stop the server anytime.
echo ===================================================
echo.

python app.py
pause
