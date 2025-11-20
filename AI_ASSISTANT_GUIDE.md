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

## Advanced Generation Parameters (Speed vs Quality Trade-offs)

### Quality Presets

**Fast Mode** (Real-time chat, quick responses):
- Faster generation, slightly lower quality
- Use when: Interactive conversations, immediate feedback needed
- Parameters: `num_beams=1, temperature=0.9`

**Balanced Mode** (Default):
- Good balance of speed and quality
- Use when: General purpose usage
- Parameters: `num_beams=3, temperature=0.8` (default)

**Quality Mode** (Final output, presentations):
- Best quality, slower generation
- Use when: Important announcements, recorded content
- Parameters: `num_beams=5, temperature=0.7, repetition_penalty=15.0`

### Available Generation Parameters

| Parameter | Default | Range | Effect |
|-----------|---------|-------|--------|
| `num_beams` | 3 | 1-10 | Beam search paths. 1=fastest (greedy), 5+=best quality |
| `temperature` | 0.8 | 0.1-2.0 | Sampling randomness. Lower=deterministic, Higher=creative |
| `top_p` | 0.8 | 0.0-1.0 | Nucleus sampling threshold |
| `top_k` | 30 | 1-100 | Top-k sampling limit |
| `repetition_penalty` | 10.0 | 1.0-20.0 | Penalize repetition. Higher=less repetition |
| `max_mel_tokens` | 1500 | 100-3000 | Maximum output length |
| `do_sample` | True | True/False | Enable sampling (False=greedy, faster) |

### Speed Optimization Tips

**For fastest generation:**
```bash
--num-beams 1 --temperature 0.9
```

**For best quality:**
```bash
--num-beams 5 --temperature 0.7 --repetition-penalty 15.0
```

**Model Architecture:**
- IndexTTS2 uses a **single model** - no smaller/faster variants
- Speed is controlled via generation parameters only
- Trade-off: Speed ↔ Quality (adjust num_beams)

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
# Short greeting (fast mode)
aispeak.bat "Hi there!" --emotion happy --num-beams 1

# Medium explanation (balanced)
aispeak.bat "Here's what I found. The results are interesting." --emotion calm

# Long response with streaming (quality mode for important content)
aispeak-stream.bat "This is comprehensive. Multiple sentences." --emotion calm --speed 0.9 --num-beams 5

# Real-time chat (prioritize speed)
aispeak-stream.bat "Quick response here." --emotion neutral --num-beams 1 --temperature 0.9
```

---

## Complete Command Reference

### Single Sentence/Short Text
```bash
aispeak.bat "text" [options]

Options:
  -v, --voice NAME           Voice name (Madison, Marty, etc.)
  --emotion NAME             Predefined emotion
  --speed N                  Playback speed (0.5-2.0)
  --num-beams N              Beam search (1=fast, 3=default, 5=quality)
  --temperature N            Sampling temperature (0.1-2.0)
  --repetition-penalty N     Repetition penalty (1.0-20.0)
  --top-p N                  Nucleus sampling (0.0-1.0)
  --top-k N                  Top-k sampling (1-100)
  -o, --output PATH          Save to file
  --no-play                  Don't auto-play
  --port N                   Server port (default: 9999)
```

### Long Text (Streaming)
```bash
aispeak-stream.bat "text" [options]

Same options as above. Text is automatically split into sentences
and processed with smart buffering for smooth playback.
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
