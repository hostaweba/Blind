# speech.py
import speech_recognition as sr
from logger import log
from speech_thread import speak
import threading
import time

recognizer = sr.Recognizer()

def process_command(command):
    """
    Process the recognized speech.
    You can replace this with your macro logic etc.
    """
    speak(f"You said: {command}")
    log(f"Processed command: {command}")
    # TODO: Add real command handling here

def callback(recognizer, audio):
    """
    This is called automatically in background when speech ends.
    """
    try:
        command = recognizer.recognize_google(audio).lower()
        log(f"Background heard: {command}")
        process_command(command)
    except sr.UnknownValueError:
        log("Background: Could not understand audio")
        # Optional: speak("Sorry, I didn't catch that.")
    except sr.RequestError as e:
        log(f"Background: Google API unavailable: {e}")
        speak("Speech service is unavailable.")
    except Exception as e:
        log(f"Background: Unexpected error: {e}")
        speak("Something went wrong.")



def start_background_listening(callback, phrase_time_limit=5):
    """
    Continuously listen in background; when user stops talking, call callback(command)
    """
    import speech_recognition as sr
    recognizer = sr.Recognizer()

    def background_loop():
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            while True:
                try:
                    print("Listening in background...")
                    audio = recognizer.listen(source, phrase_time_limit=phrase_time_limit)
                    command = recognizer.recognize_google(audio)
                    if command:
                        callback(command.lower().strip())
                except sr.UnknownValueError:
                    pass  # ignore and continue listening
                except Exception as e:
                    from speech_thread import speak
                    from logger import log
                    speak("Speech recognition error.")
                    log(f"Background listening error: {e}")
                    time.sleep(1)  # brief pause to avoid busy loop

    threading.Thread(target=background_loop, daemon=True).start()

def listen_with_google(timeout=5):
    """
    Listen from microphone and recognize speech using Google Speech Recognition.
    """
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            speak("I'm listening...")
            log("Listening from microphone...")
            audio = recognizer.listen(source, phrase_time_limit=timeout)
    except Exception as e:
        speak("Microphone error.")
        log(f"Microphone exception: {e}")
        return None

    try:
        command = recognizer.recognize_google(audio)
        log(f"Heard: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        log("Google: UnknownValueError")
        return None
    except sr.RequestError as e:
        speak("Speech recognition service is not available.")
        log(f"Google API request failed: {e}")
        return None
    except Exception as e:
        speak("Something went wrong.")
        log(f"Unexpected recognition exception: {e}")
        return None
