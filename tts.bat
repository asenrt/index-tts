@echo off
REM IndexTTS Quick Command
REM This batch file allows you to call IndexTTS from anywhere

REM Set the IndexTTS installation directory
set INDEXTTS_DIR=E:\Github\index-tts

REM Activate virtual environment and run CLI
call "%INDEXTTS_DIR%\.venv\Scripts\activate.bat" && python "%INDEXTTS_DIR%\indextts\cli.py" %*
