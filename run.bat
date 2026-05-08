@echo off
cd /d "%~dp0"
echo Starting YouTube Lead Scraper at http://127.0.0.1:5000
start "" http://127.0.0.1:5000
py app.py
pause
