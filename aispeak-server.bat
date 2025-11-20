@echo off
REM Start IndexTTS Server - Keeps model loaded for fast responses
REM Usage: aispeak-server

set INDEXTTS_DIR=E:\Github\index-tts
set PYTHONPATH=%INDEXTTS_DIR%

echo Starting IndexTTS Server...
echo This will keep the model loaded in memory for fast responses.
echo Press Ctrl+C to stop the server.
echo.

call "%INDEXTTS_DIR%\.venv\Scripts\activate.bat" && cd /d "%INDEXTTS_DIR%" && python "%INDEXTTS_DIR%\indextts\server.py" --model_dir "%INDEXTTS_DIR%\checkpoints" --config "%INDEXTTS_DIR%\checkpoints\config.yaml" --fp16
