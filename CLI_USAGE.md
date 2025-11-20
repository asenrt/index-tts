# IndexTTS Command Line Tools

This directory contains command-line tools to use IndexTTS from anywhere on your system.

## Files Created

1. **aispeak.bat** - Full-featured CLI tool with all options
2. **aispeak-quick.bat** - Quick command with default voice and auto-play

## Setup Instructions

### Add to Windows PATH

1. **Open Environment Variables:**
   - Press `Win + X` and select "System"
   - Click "Advanced system settings"
   - Click "Environment Variables"

2. **Edit PATH:**
   - Under "User variables" or "System variables", find `Path`
   - Click "Edit"
   - Click "New"
   - Add: `E:\Github\index-tts`
   - Click "OK" on all dialogs

3. **Restart your terminal** (PowerShell, CMD, etc.)

## Usage

### Full Command (aispeak)
```bash
# Basic usage
aispeak "Hello, this is a test" -v path\to\voice.wav

# With output file
aispeak "Your text here" -v examples\voice_01.wav -o output.wav

# With auto-play
aispeak "Your text here" -v examples\voice_01.wav --play

# With FP16 for faster inference
aispeak "Your text here" -v examples\voice_01.wav --fp16 --play

# All available options
aispeak "text" -v voice.wav [options]
  -o, --output_path     Output file path (default: gen.wav)
  -c, --config          Config file path
  --model_dir           Model directory
  --fp16                Use FP16 inference (faster, less VRAM)
  --deepspeed           Use DeepSpeed acceleration
  --cuda_kernel         Use CUDA kernel acceleration
  --play                Play audio immediately after generation
  --v1                  Use IndexTTS1 instead of IndexTTS2
  -f, --force           Overwrite existing output file
```

### Quick Command (aispeak-quick)
```bash
# Just speak the text with default voice
aispeak-quick "Hello, this is a quick test!"
```

## Examples

```bash
# Generate and play audio with your favorite voice
aispeak "Welcome to AI speech synthesis!" -v E:\Github\index-tts\examples\voice_07.wav --play --fp16

# Quick speak with default voice
aispeak-quick "This is amazing!"

# Save to a specific file
aispeak "Important message" -v examples\voice_01.wav -o important.wav

# Use from any directory
cd C:\Users\YourName\Documents
aispeak "I can speak from anywhere!" -v E:\Github\index-tts\examples\voice_01.wav --play
```

## Customizing Default Voice

Edit `aispeak-quick.bat` and change this line:
```batch
set DEFAULT_VOICE=%INDEXTTS_DIR%\examples\voice_01.wav
```

To your preferred voice file path.

## Troubleshooting

- **Command not found**: Make sure you've added the directory to PATH and restarted your terminal
- **Virtual environment errors**: The batch files automatically activate the venv
- **Model not found**: Ensure you've downloaded the models to the checkpoints directory
