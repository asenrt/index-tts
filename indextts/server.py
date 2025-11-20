"""
IndexTTS Server - Keep model loaded in memory for fast inference
"""
import os
import sys
import warnings
import json
import socket
import threading

warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=FutureWarning)

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

class TTSServer:
    def __init__(self, model_dir="./checkpoints", config_path="./checkpoints/config.yaml", 
                 port=9999, use_fp16=True, use_deepspeed=False, use_cuda_kernel=False):
        self.port = port
        self.model_dir = model_dir
        self.config_path = config_path
        
        print("Loading IndexTTS2 model...")
        from indextts.infer_v2 import IndexTTS2
        self.tts = IndexTTS2(
            cfg_path=config_path, 
            model_dir=model_dir,
            use_fp16=use_fp16,
            use_deepspeed=use_deepspeed,
            use_cuda_kernel=use_cuda_kernel
        )
        print("Model loaded and ready!")
        
    def play_audio(self, audio_path):
        """Play audio directly without opening default player"""
        # Try multiple audio playback methods
        
        # Method 1: playsound (simple and works well on Windows)
        try:
            from playsound import playsound
            playsound(audio_path, block=True)
            return True
        except ImportError:
            pass
        except Exception as e:
            print(f"playsound failed: {e}")
        
        # Method 2: sounddevice + soundfile
        try:
            import sounddevice as sd
            import soundfile as sf
            
            data, samplerate = sf.read(audio_path)
            sd.play(data, samplerate)
            sd.wait()
            return True
        except ImportError:
            pass
        except Exception as e:
            print(f"sounddevice failed: {e}")
        
        # Method 3: pygame
        try:
            import pygame
            pygame.mixer.init()
            pygame.mixer.music.load(audio_path)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
            return True
        except ImportError:
            pass
        except Exception as e:
            print(f"pygame failed: {e}")
        
        # Method 4: winsound (Windows only, basic playback)
        if sys.platform == "win32":
            try:
                import winsound
                winsound.PlaySound(audio_path, winsound.SND_FILENAME)
                return True
            except Exception as e:
                print(f"winsound failed: {e}")
        
        print("Warning: No audio playback method available.")
        print("Install one of: pip install playsound OR pip install sounddevice soundfile OR pip install pygame")
        return False
    
    def adjust_speed(self, audio_path, speed):
        """Adjust audio playback speed using librosa"""
        try:
            import librosa
            import soundfile as sf
            
            # Load audio
            y, sr = librosa.load(audio_path, sr=None)
            
            # Adjust speed (time-stretch) - librosa 0.10+ uses 'rate' parameter
            y_fast = librosa.effects.time_stretch(y=y, rate=speed)
            
            # Save back to same file
            sf.write(audio_path, y_fast, sr)
            
            print(f"Speed adjusted to {speed}x")
            return audio_path
        except Exception as e:
            print(f"Warning: Could not adjust speed: {e}")
            import traceback
            traceback.print_exc()
            return audio_path
    
    def handle_request(self, request_data):
        """Process a TTS request"""
        try:
            text = request_data.get("text", "")
            voice = request_data.get("voice", "examples/voice_01.wav")
            output = request_data.get("output", "gen.wav")
            play = request_data.get("play", True)
            emo_audio = request_data.get("emo_audio", None)
            emo_alpha = request_data.get("emo_alpha", 1.0)
            emo_vector = request_data.get("emo_vector", None)
            use_random = request_data.get("use_random", False)
            speed = request_data.get("speed", 1.0)
            
            print(f"[DEBUG] Received request - Speed: {speed}, Text: {text[:50]}")
            
            if not text:
                return {"status": "error", "message": "No text provided"}
            
            # Generate audio
            output_path = self.tts.infer(
                spk_audio_prompt=voice,
                text=text,
                output_path=output,
                emo_audio_prompt=emo_audio,
                emo_alpha=emo_alpha,
                emo_vector=emo_vector,
                use_random=use_random,
                verbose=False
            )
            
            print(f"[DEBUG] Audio generated: {output_path}")
            
            # Apply speed adjustment if needed
            if speed != 1.0:
                print(f"[DEBUG] Applying speed adjustment: {speed}x")
                output_path = self.adjust_speed(output_path, speed)
            else:
                print(f"[DEBUG] No speed adjustment needed (speed=1.0)")
            
            # Play audio if requested
            if play:
                self.play_audio(output_path)
            
            return {"status": "success", "output": output_path}
            
        except Exception as e:
            import traceback
            traceback.print_exc()
            return {"status": "error", "message": str(e)}
    
    def start(self):
        """Start the server"""
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind(('127.0.0.1', self.port))
        server_socket.listen(5)
        
        print(f"IndexTTS Server running on port {self.port}")
        print("Ready to receive requests!")
        
        try:
            while True:
                client_socket, address = server_socket.accept()
                threading.Thread(target=self.handle_client, args=(client_socket,)).start()
        except KeyboardInterrupt:
            print("\nShutting down server...")
            server_socket.close()
    
    def handle_client(self, client_socket):
        """Handle a single client connection"""
        try:
            data = b""
            while True:
                chunk = client_socket.recv(4096)
                if not chunk:
                    break
                data += chunk
                if b"\n\n" in data:  # End of message marker
                    break
            
            if data:
                request = json.loads(data.decode('utf-8').strip())
                response = self.handle_request(request)
                client_socket.send(json.dumps(response).encode('utf-8'))
        except Exception as e:
            error_response = {"status": "error", "message": str(e)}
            client_socket.send(json.dumps(error_response).encode('utf-8'))
        finally:
            client_socket.close()


def main():
    import argparse
    parser = argparse.ArgumentParser(description="IndexTTS Server - Keep model loaded for fast inference")
    parser.add_argument("--port", type=int, default=9999, help="Server port")
    parser.add_argument("--model_dir", type=str, default="./checkpoints", help="Model directory")
    parser.add_argument("--config", type=str, default="./checkpoints/config.yaml", help="Config file")
    parser.add_argument("--fp16", action="store_true", default=True, help="Use FP16")
    parser.add_argument("--deepspeed", action="store_true", default=False, help="Use DeepSpeed")
    parser.add_argument("--cuda_kernel", action="store_true", default=False, help="Use CUDA kernel")
    args = parser.parse_args()
    
    server = TTSServer(
        model_dir=args.model_dir,
        config_path=args.config,
        port=args.port,
        use_fp16=args.fp16,
        use_deepspeed=args.deepspeed,
        use_cuda_kernel=args.cuda_kernel
    )
    server.start()


if __name__ == "__main__":
    main()
