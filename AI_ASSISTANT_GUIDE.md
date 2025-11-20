# AI Assistant Voice Integration Guide

## Quick Start

### Server Setup (Run Once)
```powershell
aispeak-server.bat
```
Keep this running in the background.

### Basic Usage

**Single sentence/short text:**
```powershell
aispeak.bat "Your message" --voice Madison --emotion calm --speed 1.0
```

**Long text (streaming, sentence-by-sentence):**
```powershell
aispeak-stream.bat "Multiple sentences. Will be spoken immediately. No waiting for entire text." --voice Madison --emotion calm
```

---

## Voice Options

- **Madison** - Female voice (in `voices/Madison.mp3`)
- **Marty** - Male voice (in `voices/Marty.mp3`)

Add more voices by placing MP3/WAV files (5-10 seconds) in `E:\Github\index-tts2\voices\`

---

## Emotion Control

### Predefined Emotions
| Emotion | Use Case | Vector |
|---------|----------|--------|
| `calm` | Explanations, factual info | [0, 0, 0, 0, 0, 0, 0, 0.9] |
| `happy` | Positive news, greetings | [0.6, 0, 0, 0, 0, 0, 0.2, 0.4] |
| `excited` | Great news, enthusiasm | [0.7, 0, 0, 0, 0, 0, 0.8, 0.1] |
| `surprised` | Unexpected information | [0.4, 0, 0, 0.2, 0, 0, 0.9, 0] |
| `sad` | Empathy, bad news | [0, 0, 0.9, 0, 0, 0.6, 0, 0] |
| `afraid` | Warnings, urgent alerts | [0, 0, 0.3, 0.9, 0, 0, 0, 0] |
| `angry` | Frustration (use sparingly) | [0, 0.9, 0, 0, 0.4, 0, 0, 0] |
| `neutral` | Default, unbiased | [0, 0, 0, 0, 0, 0, 0, 0.5] |

### Custom Emotion Mixing
```powershell
# Gentle happiness with calmness
aispeak.bat "Text" --happy 0.4 --calm 0.6

# Surprised but calm
aispeak.bat "Text" --surprised 0.5 --calm 0.5
```

---

## Speed Control

| Speed | Use Case |
|-------|----------|
| `0.7-0.8` | Slow, thoughtful, complex topics |
| `0.9-1.0` | Normal conversational |
| `1.1-1.3` | Energetic, excited |
| `1.4-1.5` | Very fast, urgent |

---

## Context-Based Recommendations

### When Explaining Concepts
```powershell
--voice Madison --emotion calm --speed 0.9
```

### When Sharing Exciting News
```powershell
--voice Madison --emotion excited --speed 1.2
```

### When Expressing Empathy
```powershell
--voice Madison --emotion sad --speed 0.8
```

### When Surprised/Unexpected Info
```powershell
--voice Madison --emotion surprised --speed 1.1
```

### When Processing/Thinking
```powershell
--voice Madison --emotion neutral --speed 0.8
```

### When Greeting User
```powershell
--voice Madison --emotion happy --speed 1.0
```

---

## AI Assistant Prompt Template

```
You are an AI assistant with voice capabilities. When responding:

1. Analyze the emotional context of your response
2. Choose appropriate emotion and speed
3. Use aispeak-stream.bat for responses longer than 2 sentences
4. Use aispeak.bat for short replies

AVAILABLE VOICES: Madison (female), Marty (male)
EMOTIONS: calm, happy, excited, surprised, sad, neutral, afraid, angry
SPEED RANGE: 0.7 (slow) to 1.5 (fast)

EXAMPLES:
- Technical explanation: aispeak-stream.bat "..." --voice Madison --emotion calm --speed 0.9
- Exciting discovery: aispeak.bat "Wow, that's amazing!" --voice Madison --emotion excited --speed 1.2
- Empathy: aispeak.bat "I understand that's difficult." --voice Madison --emotion sad --speed 0.8
- Greeting: aispeak.bat "Hello! How can I help you today?" --voice Madison --emotion happy --speed 1.0

Choose emotion and speed based on:
- Topic complexity (complex = slower)
- Emotional tone (positive = happy/excited, neutral = calm, negative = sad)
- Urgency (urgent = faster)
```

---

## Advanced Usage

### Fine-Tuned Emotion Control
```powershell
# Very gentle, contemplative
aispeak.bat "Text" --calm 0.7 --happy 0.2 --speed 0.8

# Excited but controlled
aispeak.bat "Text" --excited 0.6 --calm 0.3 --speed 1.1
```

### Output to File (for testing)
```powershell
aispeak.bat "Test" --voice Madison -o test.wav --no-play
```

---

## Troubleshooting

**Server not running:**
```
Error: Server not running. Start it with: aispeak-server
```
Solution: Run `aispeak-server.bat` in a separate terminal

**Voice not found:**
```
Error: Voice not found: VoiceName
```
Solution: Check `E:\Github\index-tts2\voices\` folder for available voices

**Speed not working:**
Restart the server after code changes

---

## Integration Examples

### Python Integration
```python
import subprocess

def speak(text, emotion="calm", speed=1.0, voice="Madison"):
    cmd = [
        "aispeak-stream.bat" if len(text) > 100 else "aispeak.bat",
        text,
        "--voice", voice,
        "--emotion", emotion,
        "--speed", str(speed)
    ]
    subprocess.run(cmd)

# Usage
speak("Hello! How can I help you?", emotion="happy", speed=1.0)
speak("This is a long explanation that will be streamed...", emotion="calm", speed=0.9)
```

### Command Line Decision Tree
```powershell
# Short greeting
aispeak.bat "Hi there!" --emotion happy

# Medium explanation (1-3 sentences)
aispeak.bat "Here's what I found. The results are interesting. Let me explain." --emotion calm

# Long response (4+ sentences)
aispeak-stream.bat "This is a comprehensive answer. It has multiple sentences. Each will be spoken as ready. This provides immediate feedback." --emotion calm --speed 0.9
```

---

## Performance Tips

1. **Keep server running** - Don't restart between requests
2. **Use streaming for long text** - Better user experience
3. **Cache voices** - Server caches voice files automatically
4. **Adjust speed for readability** - Slower for complex topics

---

## File Locations

- **Voices:** `E:\Github\index-tts2\voices\`
- **Server:** `E:\Github\index-tts2\aispeak-server.bat`
- **Client (single):** `E:\Github\index-tts2\aispeak.bat`
- **Client (streaming):** `E:\Github\index-tts2\aispeak-stream.bat`
