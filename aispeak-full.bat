@echo off
REM IndexTTS Full Command
REM This batch file allows you to call IndexTTS from anywhere with all options

REM Set the IndexTTS installation directory
set INDEXTTS_DIR=E:\Github\index-tts2

REM Activate virtual environment and run CLI
set PYTHONPATH=%INDEXTTS_DIR%
call "%INDEXTTS_DIR%\.venv\Scripts\activate.bat" && cd /d "%INDEXTTS_DIR%" && python "%INDEXTTS_DIR%\indextts\cli.py" --model_dir "%INDEXTTS_DIR%\checkpoints" --config "%INDEXTTS_DIR%\checkpoints\config.yaml" %*
