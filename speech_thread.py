# speech_thread.py
import threading
import queue
import asyncio
from logger import log
import tempfile
import os
import pygame
from edge_tts import Communicate

# Init pygame mixer once
pygame.mixer.init()

# Modes
_silent_mode = False
USE_THREADING = True
FORCE_DIRECT = True

# Queue & worker thread
speech_queue = queue.Queue()
_worker_thread = None

def set_silent_mode(enabled: bool):
    global _silent_mode
    _silent_mode = enabled
    mode = "ON" if enabled else "OFF"
    print(f"[Silent mode]: {mode}")
    log(f"Silent mode set to {mode}")

def toggle_silent_mode():
    global _silent_mode
    _silent_mode = not _silent_mode
    mode = "ON" if _silent_mode else "OFF"
    print(f"[Silent mode]: {mode}")
    speak(f"Silent mode {mode.lower()}")
    log(f"Silent mode toggled to {mode}")

def toggle_force_direct():
    global FORCE_DIRECT
    FORCE_DIRECT = not FORCE_DIRECT
    mode = "ON" if FORCE_DIRECT else "OFF"
    print(f"[Force direct]: {mode}")
    speak(f"Force direct mode {mode.lower()}")
    log(f"Force direct mode toggled to {mode}")

def toggle_threading():
    global USE_THREADING, _worker_thread
    USE_THREADING = not USE_THREADING
    mode = "ON" if USE_THREADING else "OFF"
    print(f"[Threading]: {mode}")
    speak(f"Threading mode {mode.lower()}")
    log(f"Threading mode toggled to {mode}")
    if USE_THREADING and (_worker_thread is None or not _worker_thread.is_alive()):
        _worker_thread = threading.Thread(target=speech_worker, daemon=True)
        _worker_thread.start()
        log("[Speech worker thread started]")

def play_background_sound(file_path):
    try:
        sound = pygame.mixer.Sound(file_path)
        sound.set_volume(0.4)  # softer background
        sound.play()
    except Exception as e:
        log(f"Background sound error: {e}")    
        
def speak_with_sound(text):
    threading.Thread(target=play_background_sound, args=(r"sounds\mixkit-high-tech-bleep.wav",), daemon=True).start()
    speak(text)
        
        

async def speak_async(text: str):
    if _silent_mode:
        print(f"[Silent mode]: skipped speaking: {text}")
        log(f"Silent mode skipped: {text}")
        return

    try:
        communicate = Communicate(text, voice="en-US-AriaNeural")
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            tmpfile = f.name
        await communicate.save(tmpfile)

        pygame.mixer.music.load(tmpfile)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)

        os.remove(tmpfile)
    except Exception as e:
        print(f"[edge-tts error]: {e}")
        log(f"edge-tts error: {e}")

def speak(text: str):
    if FORCE_DIRECT or not USE_THREADING:
        print(f"[Direct speaking]: {text}")
        log(f"Direct speaking: {text}")
        asyncio.run(speak_async(text))
    else:
        print(f"[Queueing]: {text}")
        speech_queue.put(text)
        log(f"Queued to speak: {text}")

def speech_worker():
    print("[Speech worker running]")
    while True:
        text = speech_queue.get()
        if text is None:
            log("[Speech worker received shutdown signal]")
            break
        try:
            log(f"Speaking from queue: {text}")
            asyncio.run(speak_async(text))
        except Exception as e:
            print(f"[Worker speak error]: {e}")
            log(f"Worker speak error: {e}")
        finally:
            speech_queue.task_done()
