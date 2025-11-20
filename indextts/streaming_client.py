"""
Streaming TTS Client - Processes and plays text sentence-by-sentence
"""
import socket
import json
import sys
import argparse
import os
import tempfile
import re


def split_into_sentences(text):
    """Split text into sentences for streaming"""
    # Split on sentence boundaries
    sentences = re.split(r'([.!?]+\s+|\n+)', text)
    
    # Recombine sentences with their punctuation
    result = []
    current = ""
    for i, part in enumerate(sentences):
        current += part
        if re.match(r'[.!?]+\s+|\n+', part) or i == len(sentences) - 1:
            if current.strip():
                result.append(current.strip())
            current = ""
    
    return result


def send_request(text, voice="examples/voice_01.wav", output="gen.wav", 
                play=True, port=9999, emo_audio=None, emo_alpha=1.0, 
                emo_vector=None, use_random=False, speed=1.0):
    """Send a TTS request to the server"""
    request = {
        "text": text,
        "voice": voice,
        "output": output,
        "play": play,
        "emo_audio": emo_audio,
        "emo_alpha": emo_alpha,
        "emo_vector": emo_vector,
        "use_random": use_random,
        "speed": speed
    }
    
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect(('127.0.0.1', port))
        
        # Send request
        message = json.dumps(request) + "\n\n"
        client_socket.send(message.encode('utf-8'))
        
        # Receive response
        response = b""
        while True:
            chunk = client_socket.recv(4096)
            if not chunk:
                break
            response += chunk
        
        result = json.loads(response.decode('utf-8'))
        client_socket.close()
        
        return result
        
    except ConnectionRefusedError:
        return {
            "status": "error", 
            "message": "Server not running. Start it with: aispeak-server"
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}


def stream_speak(text, voice, emo_vector, speed, port):
    """Stream text sentence-by-sentence - generate next while previous plays"""
    sentences = split_into_sentences(text)
    
    print(f"[Streaming] Processing {len(sentences)} sentences...")
    
    import threading
    import queue
    
    # Queue for playback
    playback_queue = queue.Queue()
    playback_complete = threading.Event()
    
    # Playback thread - plays files sequentially
    def playback_worker():
        while True:
            item = playback_queue.get()
            if item is None:  # Poison pill to stop
                playback_complete.set()
                break
            
            audio_path = item
            try:
                # Play audio synchronously (waits for completion)
                import subprocess
                subprocess.run(['powershell', '-c', f'(New-Object Media.SoundPlayer "{audio_path}").PlaySync()'], 
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
            finally:
                # Cleanup
                try:
                    os.remove(audio_path)
                except Exception:
                    pass
            
            playback_queue.task_done()
    
    # Start playback worker thread
    playback_thread = threading.Thread(target=playback_worker, daemon=True)
    playback_thread.start()
    
    # Generate sentences and queue them for playback
    for i, sentence in enumerate(sentences, 1):
        print(f"[{i}/{len(sentences)}] Generating: {sentence[:60]}{'...' if len(sentence) > 60 else ''}")
        
        # Create unique temp file for this sentence
        fd, output_path = tempfile.mkstemp(suffix='.wav', prefix=f'tts_stream_{i}_')
        os.close(fd)
        
        # Send request - generate audio
        result = send_request(
            text=sentence,
            voice=voice,
            output=output_path,
            play=False,  # We handle playback
            port=port,
            emo_vector=emo_vector,
            speed=speed
        )
        
        if result["status"] != "success":
            print(f"✗ Error on sentence {i}: {result['message']}", file=sys.stderr)
            continue
        
        # Add to playback queue
        playback_queue.put(output_path)
        # Continue immediately to generate next sentence while this one plays
    
    # Signal end of playback
    playback_queue.put(None)
    
    # Wait for all playback to complete
    playback_complete.wait()
    print("[Streaming] Complete!")


def main():
    parser = argparse.ArgumentParser(description="IndexTTS Streaming Client")
    parser.add_argument("text", type=str, help="Text to synthesize (will be split into sentences)")
    parser.add_argument("-v", "--voice", type=str, default="voice_01", help="Voice name")
    parser.add_argument("--port", type=int, default=9999, help="Server port")
    parser.add_argument("--speed", type=float, default=1.0, help="Playback speed (0.5-2.0)")
    
    # Emotion control
    parser.add_argument("--emotion", type=str, choices=['happy', 'angry', 'sad', 'afraid', 'disgusted', 'melancholic', 'surprised', 'calm', 'excited', 'neutral'], 
                       help="Predefined emotion")
    parser.add_argument("--happy", type=float, default=0.0)
    parser.add_argument("--angry", type=float, default=0.0)
    parser.add_argument("--sad", type=float, default=0.0)
    parser.add_argument("--afraid", type=float, default=0.0)
    parser.add_argument("--disgusted", type=float, default=0.0)
    parser.add_argument("--melancholic", type=float, default=0.0)
    parser.add_argument("--surprised", type=float, default=0.0)
    parser.add_argument("--calm", type=float, default=0.0)
    
    args = parser.parse_args()
    
    # Resolve voice path
    VOICES_DIR = "E:/Github/index-tts2/voices"
    voice_path = args.voice
    
    if not ('/' in voice_path or '\\' in voice_path or '.' in voice_path):
        mp3_path = os.path.join(VOICES_DIR, f"{voice_path}.mp3")
        wav_path = os.path.join(VOICES_DIR, f"{voice_path}.wav")
        
        if os.path.exists(mp3_path):
            voice_path = mp3_path
        elif os.path.exists(wav_path):
            voice_path = wav_path
        else:
            example_wav = f"examples/{voice_path}.wav"
            if os.path.exists(example_wav):
                voice_path = example_wav
            else:
                print(f"✗ Voice not found: {voice_path}", file=sys.stderr)
                sys.exit(1)
    
    # Emotion presets
    EMOTION_PRESETS = {
        'happy': [0.6, 0, 0, 0, 0, 0, 0.2, 0.4],
        'angry': [0, 0.9, 0, 0, 0.4, 0, 0, 0],
        'sad': [0, 0, 0.9, 0, 0, 0.6, 0, 0],
        'afraid': [0, 0, 0.3, 0.9, 0, 0, 0, 0],
        'disgusted': [0, 0.3, 0, 0, 0.9, 0, 0, 0],
        'melancholic': [0, 0, 0.5, 0, 0, 0.9, 0, 0],
        'surprised': [0.4, 0, 0, 0.2, 0, 0, 0.9, 0],
        'calm': [0, 0, 0, 0, 0, 0, 0, 0.9],
        'excited': [0.7, 0, 0, 0, 0, 0, 0.8, 0.1],
        'neutral': [0, 0, 0, 0, 0, 0, 0, 0.5],
    }
    
    # Determine emotion vector
    emo_vector = None
    if args.emotion:
        emo_vector = EMOTION_PRESETS[args.emotion]
    elif any([args.happy, args.angry, args.sad, args.afraid, args.disgusted, args.melancholic, args.surprised, args.calm]):
        emo_vector = [
            args.happy, args.angry, args.sad, args.afraid,
            args.disgusted, args.melancholic, args.surprised, args.calm
        ]
    
    # Stream and speak
    stream_speak(args.text, voice_path, emo_vector, args.speed, args.port)


if __name__ == "__main__":
    main()
