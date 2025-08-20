import os
import subprocess
import psutil
import shutil
import webbrowser
import threading
import tkinter as tk
import keyboard
from datetime import datetime
import time

# Import from my modules
from logger import log
import macros                            # <-- import whole module to access macros.macros
from macros import save_macro, run_macro
from screen import describe_screen
from gui import show_or_focus_input_box
from utils import confirm_action
from speech import listen_with_google, start_background_listening
from speech_thread import speak, set_silent_mode, toggle_force_direct, toggle_threading, toggle_silent_mode, play_background_sound,speak_with_sound
from reminders import add_reminder, start_reminder_thread
from utils import read_file_autodetect

set_silent_mode(False) # silent mode OFF (default)
home = os.path.expanduser("~")

# Initialize hidden Tkinter window
root = tk.Tk()
root.withdraw()

def process_command(command):
    command = command.lower().strip()
    log(f"Heard: {command}")

    # Check if it's a learned macro
    if command in macros.macros:
        run_macro(command, process_command)
        speak("Done running your macro.")
        return

    # === Built-in commands ===
    if command == "help":
        speak("You can say: input box, list files, create folder, delete, rename, "
              "read file, open, close, search, dictate note, remind me, what window is active, "
              "or say quit to exit.")

    elif command in ("input box", "input", 'box'):
        show_or_focus_input_box(root, process_command)
        threading.Thread(target=lambda: speak("I am here.")).start() #start threading

    elif "list files" in command:
        files = os.listdir(home)
        speak("Top files: " + ", ".join(files[:10]))

    elif "create folder" in command:
        name = command.replace("create folder", "").strip()
        if name:
            os.makedirs(os.path.join(home, name), exist_ok=True)
            speak(f"Folder '{name}' created.")
        else:
            speak("Please say the folder name after create folder.")

    elif "delete" in command:
        name = command.replace("delete", "").strip()
        full_path = os.path.join(home, name)
        if name and os.path.exists(full_path):
            if confirm_action(f"Are you sure you want to delete {name}?"):
                if os.path.isdir(full_path):
                    shutil.rmtree(full_path)
                else:
                    os.remove(full_path)
                speak(f"{name} deleted.")
            else:
                speak("Delete cancelled.")
        else:
            speak("File or folder not found.")

    elif "rename" in command:
        parts = command.replace("rename", "").strip().split(" to ")
        if len(parts) == 2:
            old, new = parts[0].strip(), parts[1].strip()
            old_path = os.path.join(home, old)
            new_path = os.path.join(home, new)
            if os.path.exists(old_path):
                os.rename(old_path, new_path)
                speak(f"Renamed '{old}' to '{new}'.")
            else:
                speak(f"File or folder '{old}' not found.")
        else:
            speak("Say: rename old name to new name.")



    elif "read file" in command:
        name = command.replace("read file", "").strip()
        file_path = os.path.join(home, name)
        if os.path.isfile(file_path):
            content = read_file_autodetect(file_path, 300)
            speak(content)
        else:
            speak(f"File '{name}' not found.")




    elif "open" in command:
        app = command.replace("open", "").strip()
        if app:
            try:
      
                subprocess.Popen(app + ".exe")
                speak_with_sound(f"Opened {app}.")
            except Exception:
                speak(f"Could not open {app}.")
        else:
            speak("Say the name of the app after open.")
            

    elif "close" in command:
        app = command.replace("close", "").strip()
        closed = False
        for p in psutil.process_iter(['name']):
            if app.lower() in p.info['name'].lower():
                p.terminate()
                closed = True
        if closed:
            speak(f"Closed {app}.")
        else:
            speak(f"Could not find running {app}.")

    elif "search" in command:
        query = command.replace("search", "").strip()
        if query:
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)
            speak(f"Searching for {query}.")
        else:
            speak("Say search followed by your query.")

    elif "dictate note" in command:
        speak("Start dictating now.")
        try:
            text = listen_with_google()
            if text and text.strip():
                filename = os.path.join(home, f"note_{datetime.now().strftime('%Y%m%d%H%M%S')}.txt")
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(text)
                log(f"Note saved to: {filename} with content: {text}")
                speak("Note saved.")
            else:
                speak("Sorry, didn't catch that.")
                log("Dictate note failed: no text returned.")
        except Exception as e:
            speak("Something went wrong while saving the note.")
            log(f"Error during dictate note: {e}")




    elif "remind me" in command:
        speak("What should I remind you?")
        reminder_text = listen_with_google()
        speak("When? For example, say '15:30' for 3:30 PM.")
        time_text = listen_with_google()
        if reminder_text and time_text:
            add_reminder(reminder_text, time_text)
            speak("Reminder added.")
        else:
            speak("Reminder not set properly.")

    elif "what window is active" in command:
        describe_screen()

    elif "start work" in command and "save as macro" in command:
        macro_name = "start work"
        actions = ["open word", "open browser"]
        save_macro(macro_name, actions)
        speak(f"Macro '{macro_name}' saved.")

    elif command in ("quit", "exit", 'bye-bye', 'bye', "goodbye"):
        set_silent_mode(False) 
        sound_file = os.path.join("sounds", "computer-startup-music-97699.mp3")
        threading.Thread(target=play_background_sound, args=(sound_file,), daemon=True).start()
        speak("Goodbye! Have a productive day!.")
        os._exit(0)

    else:
        speak("Sorry, I didn't understand. Say help to know what you can do.")


            
           

def voice_listener():
    # Start background listening, run process_command in tkinter thread
    start_background_listening(lambda cmd: root.after(0, process_command, cmd))

            
            

def hotkey_listener():
    keyboard.add_hotkey('ctrl+alt+i', lambda: root.after(0, show_or_focus_input_box, root, process_command))
    keyboard.add_hotkey('ctrl+alt+s', toggle_silent_mode)    # toggle silent mode
    keyboard.add_hotkey('ctrl+alt+f', toggle_force_direct)   # toggle force direct speak
    keyboard.add_hotkey('ctrl+alt+t', toggle_threading)      # toggle threaded speaking

    keyboard.wait()
    


def main():

    sound_file = os.path.join("sounds", "startup-sound-variation-6.mp3")
    threading.Thread(target=play_background_sound, args=(sound_file,), daemon=True).start()
    speak("Welcome to EchoDesk.")

    start_reminder_thread()
    voice_listener()  # starts background listening
    threading.Thread(target=hotkey_listener, daemon=True).start()
    root.mainloop()

    
    

    

if __name__ == "__main__":
    main()



'''
If you still want even faster:
run the command itself in a separate thread too:

another idea
------------
def process_command(command):
    log(f"Processing command: {command}")

    if "open notepad" in command:
        threading.Thread(target=lambda: subprocess.Popen("notepad.exe")).start()
        speak("Opened notepad.")
    else:
        speak(f"You said: {command}")

    log(f"Processed command: {command}")
'''