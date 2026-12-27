@echo off
title Game Voice Translator Overlay
cd /d "%~dp0"
echo ========================================================
echo   GAME VOICE TRANSLATOR - WASAPI REAL-TIME LOOPBACK
echo ========================================================
echo.
echo [1/2] Menjalankan Audio Engine & Server Streaming...
start "" "http://127.0.0.1:8765/index.html"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" server.py
) else (
    python server.py
)
pause
