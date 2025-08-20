from speech import listen_with_google, start_background_listening

from speech_thread import speak
from logger import log
import chardet

def confirm_action(prompt, retries=2):
    """
    Ask user to confirm an action by voice.
    Returns True if user says yes, False otherwise.
    """
    for attempt in range(retries + 1):
        speak(prompt + " Please say yes or no.")
        answer = listen_with_google()
        if answer:
            answer = answer.lower()
            if "yes" in answer or "yeah" in answer or "sure" in answer:
                log(f"User confirmed: {answer}")
                return True
            elif "no" in answer or "nah" in answer:
                log(f"User declined: {answer}")
                return False
            else:
                speak("Sorry, I didn't understand. Please say yes or no.")
        else:
            speak("I didn't catch that.")
    # Default to no after retries
    log("User failed to confirm after retries. Defaulting to no.")
    return False





def read_file_autodetect(file_path, num_chars=300):
    """
    Auto-detect encoding and read first `num_chars` characters from file.
    """
    try:
        # Read small chunk to guess encoding
        with open(file_path, 'rb') as f:
            raw_data = f.read(4096)
        result = chardet.detect(raw_data)
        encoding = result.get('encoding', 'utf-8') or 'utf-8'

        with open(file_path, 'r', encoding=encoding) as f:
            return f.read(num_chars)
    except Exception as e:
        return f"Error reading file: {e}"
