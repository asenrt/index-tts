@echo off
REM IndexTTS Quick Client - Connects to running server for instant speech
REM Usage: aispeak "Your text here"

REM Set the IndexTTS installation directory
set INDEXTTS_DIR=E:\Github\index-tts2

REM Connect to server for instant generation
set PYTHONPATH=%INDEXTTS_DIR%
cd /d "%INDEXTTS_DIR%" && "%INDEXTTS_DIR%\.venv\Scripts\python.exe" indextts\client.py %*
exit /b %errorlevel%
