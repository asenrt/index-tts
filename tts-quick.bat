@echo off
REM IndexTTS Quick Speak - Default voice with auto-play
REM Usage: tts-quick "Your text here"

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

REM Activate virtual environment and run CLI with --play flag
call "%INDEXTTS_DIR%\.venv\Scripts\activate.bat" && python "%INDEXTTS_DIR%\indextts\cli.py" %1 --voice "%DEFAULT_VOICE%" --play --fp16
