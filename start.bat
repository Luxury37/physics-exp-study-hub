@echo off
chcp 65001 >nul
echo Starting Physics Experiment Study Hub on http://127.0.0.1:8766 ...
start "" "http://127.0.0.1:8766"
python "%~dp0server.py"
pause
