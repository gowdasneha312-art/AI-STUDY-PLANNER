# AI STUDY PLANNER - PowerShell Starter
Write-Host "===================================================" -ForegroundColor Cyan
Write-Host "            AI STUDY PLANNER CHATBOT" -ForegroundColor Cyan
Write-Host "===================================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Checking Python..." -ForegroundColor Yellow
python --version

Write-Host "Installing requirements..." -ForegroundColor Yellow
python -m pip install -r requirements.txt

Write-Host ""
Write-Host "Starting Web Server on http://127.0.0.1:5000 ..." -ForegroundColor Green
Write-Host "Opening your browser now..." -ForegroundColor Green
Start-Process "http://127.0.0.1:5000"

python app.py
