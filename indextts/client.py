"""
IndexTTS Client - Send requests to the TTS server
"""
import socket
import json
import sys
import argparse
import os
import tempfile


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


def main():
    parser = argparse.ArgumentParser(description="IndexTTS Client", 
                                   formatter_class=argparse.RawDescriptionHelpFormatter,
                                   epilog="""
Examples:
  aispeak "Hello!" --emotion happy
  aispeak "I'm sorry" --emotion sad --emo-strength 0.8
  aispeak "Wow!" --happy 0.8 --surprised 0.5
                                   """)
    parser.add_argument("text", type=str, help="Text to synthesize")
    parser.add_argument("-v", "--voice", type=str, default="voice_01", help="Voice name (without extension) or full path")
    parser.add_argument("-o", "--output", type=str, default=None, help="Output file (default: temp file, auto-deleted)")
    parser.add_argument("--no-play", action="store_true", help="Don't play audio")
    parser.add_argument("--keep-file", action="store_true", help="Keep the output file (don't delete temp file)")
    parser.add_argument("--port", type=int, default=9999, help="Server port")
    
    # Emotion control
    emo_group = parser.add_argument_group('Emotion Control')
    emo_group.add_argument("--emotion", type=str, choices=['happy', 'angry', 'sad', 'afraid', 'disgusted', 'melancholic', 'surprised', 'calm', 'excited', 'neutral'], 
                          help="Predefined emotion preset")
    emo_group.add_argument("--emo-audio", type=str, default=None, help="Emotion reference audio")
    emo_group.add_argument("--emo-strength", type=float, default=1.0, help="Emotion strength (0.0-1.0)")
    emo_group.add_argument("--random", action="store_true", default=False, help="Random sampling")
    emo_group.add_argument("--happy", type=float, default=0.0, help="Happy level (0.0-1.0)")
    emo_group.add_argument("--angry", type=float, default=0.0, help="Angry level (0.0-1.0)")
    emo_group.add_argument("--sad", type=float, default=0.0, help="Sad level (0.0-1.0)")
    emo_group.add_argument("--afraid", type=float, default=0.0, help="Afraid level (0.0-1.0)")
    emo_group.add_argument("--disgusted", type=float, default=0.0, help="Disgusted level (0.0-1.0)")
    emo_group.add_argument("--melancholic", type=float, default=0.0, help="Melancholic level (0.0-1.0)")
    emo_group.add_argument("--surprised", type=float, default=0.0, help="Surprised level (0.0-1.0)")
    emo_group.add_argument("--calm", type=float, default=0.0, help="Calm level (0.0-1.0)")
    
    # Speed control
    parser.add_argument("--speed", type=float, default=1.0, help="Playback speed (0.5-2.0, default: 1.0)")
    
    args = parser.parse_args()
    
    # Resolve voice path - check if it's a name or full path
    VOICES_DIR = "E:/Github/index-tts2/voices"
    voice_path = args.voice
    
    # If it doesn't contain a path separator or extension, treat as voice name
    if not ('/' in voice_path or '\\' in voice_path or '.' in voice_path):
        # Try .mp3 first, then .wav
        mp3_path = os.path.join(VOICES_DIR, f"{voice_path}.mp3")
        wav_path = os.path.join(VOICES_DIR, f"{voice_path}.wav")
        
        if os.path.exists(mp3_path):
            voice_path = mp3_path
        elif os.path.exists(wav_path):
            voice_path = wav_path
        else:
            # Fallback to examples folder
            example_wav = f"examples/{voice_path}.wav"
            if os.path.exists(example_wav):
                voice_path = example_wav
            else:
                print(f"✗ Voice not found: {voice_path}", file=sys.stderr)
                print(f"  Checked: {mp3_path}, {wav_path}, {example_wav}", file=sys.stderr)
                sys.exit(1)
    
    # Use temp file if no output specified
    use_temp = args.output is None
    if use_temp:
        # Create temp file
        fd, output_path = tempfile.mkstemp(suffix='.wav', prefix='tts_')
        os.close(fd)  # Close the file descriptor
    else:
        output_path = args.output
    
    # Emotion presets
    EMOTION_PRESETS = {
        'happy': [0.6, 0, 0, 0, 0, 0, 0.2, 0.4],  # Less intense, more calm happy
        'angry': [0, 0.9, 0, 0, 0.4, 0, 0, 0],
        'sad': [0, 0, 0.9, 0, 0, 0.6, 0, 0],
        'afraid': [0, 0, 0.3, 0.9, 0, 0, 0, 0],
        'disgusted': [0, 0.3, 0, 0, 0.9, 0, 0, 0],
        'melancholic': [0, 0, 0.5, 0, 0, 0.9, 0, 0],
        'surprised': [0.4, 0, 0, 0.2, 0, 0, 0.9, 0],
        'calm': [0, 0, 0, 0, 0, 0, 0, 0.9],
        'excited': [0.7, 0, 0, 0, 0, 0, 0.8, 0.1],  # This is the more energetic one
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
    
    result = send_request(
        text=args.text,
        voice=voice_path,
        output=output_path,
        play=not args.no_play,
        port=args.port,
        emo_audio=args.emo_audio,
        emo_alpha=args.emo_strength,
        emo_vector=emo_vector,
        use_random=args.random,
        speed=args.speed
    )
    
    if result["status"] == "success":
        if args.output:
            print(f"✓ Audio saved: {result['output']}")
        # No output for temp files - silent mode
        
        # Clean up temp file if not keeping it
        if use_temp and not args.keep_file:
            try:
                os.remove(output_path)
            except Exception:
                pass
    else:
        print(f"✗ Error: {result['message']}", file=sys.stderr)
        # Clean up temp file on error
        if use_temp and os.path.exists(output_path):
            try:
                os.remove(output_path)
            except Exception:
                pass
        sys.exit(1)


if __name__ == "__main__":
    main()
