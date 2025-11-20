@echo off
REM IndexTTS Quick Client - Connects to running server for instant speech
REM Usage: aispeak "Your text here"

REM Set the IndexTTS installation directory
set INDEXTTS_DIR=E:\Github\index-tts

REM Default voice (you can change this to your preferred voice)
set DEFAULT_VOICE=%INDEXTTS_DIR%\examples\voice_01.wav

REM Check if voice file exists, otherwise use the first available example
if not exist "%DEFAULT_VOICE%" (
    for %%f in ("%INDEXTTS_DIR%\examples\voice_*.wav") do (
        set DEFAULT_VOICE=%%f
        goto :found
    )
)
:found

REM Connect to server for instant generation
set PYTHONPATH=%INDEXTTS_DIR%
call "%INDEXTTS_DIR%\.venv\Scripts\activate.bat" && cd /d "%INDEXTTS_DIR%" && python "%INDEXTTS_DIR%\indextts\client.py" %* --voice "%DEFAULT_VOICE%"
