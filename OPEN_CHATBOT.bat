@echo off
title AI STUDY PLANNER - Launcher
cls
echo ===================================================
echo             OPENING AI STUDY PLANNER
echo ===================================================
echo.
echo Opening AI Study Planner in your web browser...
start "" "%~dp0index.html"
echo.
echo If your browser did not open automatically,
echo double-click index.html in this folder.
echo ===================================================
timeout /t 3 >nul
exit
