# IndexTTS Fast Server Mode

## Quick Start

### 1. Start the Server (One Time)
Open a PowerShell window and run:
```bash
cd E:\Github\index-tts
.\aispeak-server.bat
```

Leave this window open. The model will load once and stay in memory.

### 2. Use AI Speech (Instant!)
From any other terminal or application:
```bash
aispeak "Hello, this is instant AI speech!"
```

## How It Works

**Server Mode (Recommended for AI Assistants):**
- ✅ Load model ONCE
- ✅ Keep in memory
- ✅ Instant responses (< 2 seconds)
- ✅ Direct audio playback (no media player popup)
- ✅ Perfect for AI assistant integration

**Standalone Mode (Single use):**
- Loads model every time (30+ seconds)
- Use `aispeak-full.bat` for this mode

## Commands

### Server
```bash
# Start server (run once, keep open)
aispeak-server

# Optional parameters
aispeak-server --port 9999 --fp16 --cuda_kernel
```

### Client (Fast!)
```bash
# Basic usage (uses default voice)
aispeak "Your text here"

# With custom voice
aispeak "Your text here" -v path\to\voice.wav

# Save without playing
aispeak "Your text here" --no-play -o output.wav

# With emotion control
aispeak "Exciting news!" --emo-audio examples\emo_happy.wav --emo-alpha 0.8
```

## Integration with AI Assistants

Perfect for real-time AI voice responses:

**Python Example:**
```python
from indextts.client import send_request

# Send TTS request to running server
result = send_request(
    text="Hello from AI assistant!",
    voice="examples/voice_01.wav",
    play=True
)
```

**Direct Socket Example:**
```python
import socket
import json

def ai_speak(text):
    request = {"text": text, "voice": "examples/voice_01.wav", "play": True}
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('127.0.0.1', 9999))
    sock.send((json.dumps(request) + "\n\n").encode())
    response = sock.recv(4096)
    sock.close()
    return json.loads(response)

# Usage
ai_speak("I am your AI assistant!")
```

## Performance Comparison

| Mode | First Call | Subsequent Calls |
|------|-----------|------------------|
| Standalone (aispeak-full) | 30-60s | 30-60s each time |
| Server Mode (aispeak) | 30-60s (server start) | 1-3s |

## Auto-Start Server on Boot (Optional)

1. Create a scheduled task or startup shortcut
2. Target: `E:\Github\index-tts\aispeak-server.bat`
3. Run minimized in background

## Troubleshooting

**Server not running:**
```bash
# Check if server is running
netstat -ano | findstr :9999

# Start server
aispeak-server
```

**Port already in use:**
```bash
# Use different port
aispeak-server --port 9998
aispeak "test" --port 9998
```

**Audio playback issues:**
The server uses `sounddevice` for direct audio playback (no popup). If you get audio errors, the fallback is `pygame` or system player.
