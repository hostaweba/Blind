import json
from logger import log
from speech import listen_with_google, start_background_listening

from speech_thread import speak # so assistant can give feedback

macros_file = "macros.json"

try:
    with open(macros_file, 'r') as f:
        macros = json.load(f)
except Exception:
    macros = {}

def save_macro(trigger, actions):
    """
    Save a new macro: trigger phrase -> list of actions
    """
    macros[trigger] = actions
    with open(macros_file, 'w') as f:
        json.dump(macros, f, indent=2)
    log(f"Macro saved: {trigger} -> {actions}")
    speak(f"Macro saved. When you say '{trigger}', I will run those actions.")

def run_macro(trigger, process_command):
    """
    Run the macro by its trigger.
    """
    actions = macros.get(trigger)
    if actions:
        log(f"Running macro: {trigger} -> {actions}")
        speak(f"Running macro for: {trigger}")
        for act in actions:
            process_command(act)
    else:
        speak("Sorry, I couldn't find that macro.")
        log(f"Macro not found: {trigger}")

def list_macros():
    """
    List all saved macros.
    """
    if macros:
        speak("Here are your saved macros:")
        for trigger, actions in macros.items():
            speak(f"When you say '{trigger}', it will do: {', '.join(actions)}")
    else:
        speak("You don't have any saved macros yet.")

def delete_macro(trigger):
    """
    Delete a macro by its trigger.
    """
    if trigger in macros:
        del macros[trigger]
        with open(macros_file, 'w') as f:
            json.dump(macros, f, indent=2)
        log(f"Deleted macro: {trigger}")
        speak(f"Macro '{trigger}' has been deleted.")
    else:
        speak("I couldn't find that macro to delete.")
        log(f"Tried to delete non-existing macro: {trigger}")
