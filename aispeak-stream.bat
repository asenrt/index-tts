@echo off
REM IndexTTS Streaming Client - Speaks sentence-by-sentence for immediate feedback
REM Usage: aispeak-stream "Your long text here..."

REM Set the IndexTTS installation directory
set INDEXTTS_DIR=E:\Github\index-tts2

REM Connect to server for streaming generation
set PYTHONPATH=%INDEXTTS_DIR%
cd /d "%INDEXTTS_DIR%" && "%INDEXTTS_DIR%\.venv\Scripts\python.exe" indextts\streaming_client.py %*
exit /b %errorlevel%
