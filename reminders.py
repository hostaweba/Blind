from datetime import datetime
import time
import threading
from speech import listen_with_google, start_background_listening

from speech_thread import speak
from logger import log

reminders = []

def add_reminder(text, time_part):
    """
    Add a reminder for a specific HH:MM time.
    """
    reminders.append({'text': text.strip(), 'time': time_part.strip()})
    speak(f"Reminder set for {time_part}: {text}")
    log(f"Added reminder: '{text}' at {time_part}")

def list_reminders():
    """
    Speak out all current reminders.
    """
    if reminders:
        speak("Here are your reminders:")
        for r in reminders:
            speak(f"At {r['time']}: {r['text']}")
    else:
        speak("You don't have any reminders right now.")

def delete_reminder(text_or_time):
    """
    Delete reminder(s) by matching text or time.
    """
    global reminders
    removed = [r for r in reminders if text_or_time in r['text'] or text_or_time in r['time']]
    if removed:
        reminders = [r for r in reminders if r not in removed]
        for r in removed:
            log(f"Deleted reminder: '{r['text']}' at {r['time']}")
        speak(f"Deleted {len(removed)} reminder(s).")
    else:
        speak("I couldn't find any reminder matching that.")

def reminder_checker():
    """
    Check reminders every 30 seconds and speak them when it's time.
    """
    while True:
        now = datetime.now().strftime('%H:%M')
        for r in reminders.copy():
            if r['time'] == now:
                speak(f"Reminder: {r['text']}")
                log(f"Triggered reminder: '{r['text']}' at {r['time']}")
                reminders.remove(r)
        time.sleep(30)

def start_reminder_thread():
    """
    Start the reminder checker in a background thread.
    """
    threading.Thread(target=reminder_checker, daemon=True).start()
