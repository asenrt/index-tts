@echo off
REM Start IndexTTS Server - Keeps model loaded for fast responses
REM Usage: aispeak-server

set INDEXTTS_DIR=E:\Github\index-tts2

echo Starting IndexTTS Server...
echo This will keep the model loaded in memory for fast responses.
echo Press Ctrl+C to stop the server.
echo.

cd /d "%INDEXTTS_DIR%"
set PYTHONPATH=%INDEXTTS_DIR%
"%INDEXTTS_DIR%\.venv\Scripts\python.exe" indextts\server.py --model_dir checkpoints --config checkpoints\config.yaml --fp16
