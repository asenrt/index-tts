@echo off
REM Create Portable IndexTTS Package
REM This script creates a portable version you can move to other machines

echo ========================================
echo Creating Portable IndexTTS Package
echo ========================================
echo.

set SOURCE_DIR=%~dp0
set PORTABLE_DIR=%SOURCE_DIR%IndexTTS-Portable

echo Creating portable directory...
mkdir "%PORTABLE_DIR%" 2>nul

REM Copy essential files only
echo Copying inference code...
xcopy /E /I /Y "%SOURCE_DIR%indextts" "%PORTABLE_DIR%\indextts"

echo Copying models...
xcopy /E /I /Y "%SOURCE_DIR%checkpoints" "%PORTABLE_DIR%\checkpoints"

echo Copying examples...
xcopy /E /I /Y "%SOURCE_DIR%examples" "%PORTABLE_DIR%\examples"

REM Copy batch files
echo Copying launch scripts...
copy /Y "%SOURCE_DIR%aispeak-server.bat" "%PORTABLE_DIR%\"
copy /Y "%SOURCE_DIR%aispeak.bat" "%PORTABLE_DIR%\"

REM Create requirements file with only inference dependencies
echo Creating requirements file...
(
echo torch
echo torchaudio
echo transformers
echo omegaconf
echo librosa
echo soundfile
echo gradio
echo pandas
) > "%PORTABLE_DIR%\requirements-portable.txt"

REM Create setup script for new machines
echo Creating setup script for new machines...
(
echo @echo off
echo echo Installing IndexTTS Portable...
echo echo.
echo echo 1. Creating virtual environment...
echo python -m venv venv
echo.
echo echo 2. Installing dependencies...
echo call venv\Scripts\activate.bat
echo pip install -r requirements-portable.txt
echo.
echo echo 3. Setup complete!
echo echo.
echo echo To use:
echo echo   1. Run: aispeak-server.bat
echo echo   2. In another terminal: aispeak.bat "Your text"
echo echo.
echo pause
) > "%PORTABLE_DIR%\SETUP.bat"

REM Create portable launcher scripts
echo Creating portable launchers...
(
echo @echo off
echo set INDEXTTS_DIR=%%~dp0
echo set PYTHONPATH=%%INDEXTTS_DIR%%
echo call "%%INDEXTTS_DIR%%venv\Scripts\activate.bat" ^^^&^^^& cd /d "%%INDEXTTS_DIR%%" ^^^&^^^& python "%%INDEXTTS_DIR%%indextts\server.py" --model_dir "%%INDEXTTS_DIR%%checkpoints" --config "%%INDEXTTS_DIR%%checkpoints\config.yaml" --fp16
) > "%PORTABLE_DIR%\aispeak-server.bat"

(
echo @echo off
echo set INDEXTTS_DIR=%%~dp0
echo set DEFAULT_VOICE=%%INDEXTTS_DIR%%examples\voice_01.wav
echo set PYTHONPATH=%%INDEXTTS_DIR%%
echo call "%%INDEXTTS_DIR%%venv\Scripts\activate.bat" ^^^&^^^& cd /d "%%INDEXTTS_DIR%%" ^^^&^^^& python "%%INDEXTTS_DIR%%indextts\client.py" %%* --voice "%%DEFAULT_VOICE%%"
) > "%PORTABLE_DIR%\aispeak.bat"

REM Create README
(
echo # IndexTTS Portable Edition
echo.
echo ## First Time Setup
echo.
echo 1. Make sure Python 3.10+ is installed
echo 2. Run SETUP.bat
echo 3. Wait for installation to complete
echo.
echo ## Usage
echo.
echo 1. Start the server: aispeak-server.bat
echo 2. Use from any terminal: aispeak "Your text here"
echo.
echo ## Emotion Control
echo.
echo aispeak "Hello!" --emotion happy
echo aispeak "I'm sorry" --emotion sad
echo aispeak "Wow!" --surprised 0.9
echo.
echo ## Available Emotions
echo happy, angry, sad, afraid, disgusted, melancholic, surprised, calm, excited, neutral
echo.
echo ## File Size
echo - Total: ~3-5 GB ^(mostly model weights^)
echo - Models cannot be compressed without quality loss
echo.
echo ## Moving to Another Machine
echo.
echo 1. Copy entire IndexTTS-Portable folder
echo 2. Run SETUP.bat on new machine
echo 3. Done!
) > "%PORTABLE_DIR%\README.txt"

echo.
echo ========================================
echo Package created: %PORTABLE_DIR%
echo ========================================
echo.
echo Next steps:
echo 1. The package is ready in: IndexTTS-Portable
echo 2. You can zip it or copy it to another machine
echo 3. On new machine: Run SETUP.bat first
echo.
echo Size: ~3-5 GB (mostly models)
echo.
pause
