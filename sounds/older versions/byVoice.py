# VoiceDesk Assistant - force speech engine to reinitialize each time to keep audio speaking

import speech_recognition as sr
import pyttsx3
import os
import subprocess
import webbrowser
import psutil
import time
import shutil

import pytesseract
from PIL import ImageGrab

recognizer = sr.Recognizer()
opened_apps = {}

def speak(message):
    print("Assistant:", message)
    engine = pyttsx3.init()
    engine.say(message)
    engine.runAndWait()
    

    
    

def listen():
    with sr.Microphone() as source:
        print("I'm listening...")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        print("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Speech service is unavailable.")
        return ""

def open_app(name):
    try:
        process = subprocess.Popen([name])
        opened_apps[name] = process
        time.sleep(1)
        speak(f"Successfully opened {name}.")
    except Exception:
        speak(f"Couldn't open {name}.")

def close_app(name):
    process = opened_apps.get(name)
    if process and process.poll() is None:
        process.terminate()
        speak(f"Closed {name}.")
        del opened_apps[name]
    else:
        found = False
        for p in psutil.process_iter(['name']):
            if name.lower() in p.info['name'].lower():
                p.terminate()
                found = True
        if found:
            speak(f"Closed {name}.")
        else:
            speak(f"Couldn't find any running {name} to close.")

def list_files(folder):
    try:
        files = os.listdir(folder)
        if files:
            speak("Files are:")
            for f in files:
                speak(f)
        else:
            speak("Folder is empty.")
    except Exception as e:
        speak(f"Error: {e}")

def create_folder(name):
    try:
        os.makedirs(name, exist_ok=True)
        speak(f"Folder {name} created.")
    except Exception as e:
        speak(f"Error: {e}")

def delete_item(path):
    try:
        if os.path.isdir(path):
            shutil.rmtree(path)
            speak(f"Folder {path} deleted.")
        else:
            os.remove(path)
            speak(f"File {path} deleted.")
    except Exception as e:
        speak(f"Error: {e}")

def rename_item(old, new):
    try:
        os.rename(old, new)
        speak(f"Renamed to {new}.")
    except Exception as e:
        speak(f"Error: {e}")

def web_search(query):
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)
    speak(f"Here are the results for {query}.")

def read_file(file):
    try:
        with open(file, 'r') as f:
            content = f.read(300)
            speak("Reading file content:")
            speak(content)
    except Exception as e:
        speak(f"Error: {e}")



import win32gui # pywin32 or pygetwindow to get all windows
import win32process # close_visible_apps_except_assistant()

def close_visible_apps_except_assistant():
    current_pid = os.getpid()
    process = psutil.Process(current_pid)
    protected_pids = {current_pid}
    protected_pids.update(child.pid for child in process.children(recursive=True))

    closed_any = False
    seen_pids = set()

    def enum_handler(hwnd, _):
        if win32gui.IsWindowVisible(hwnd):
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            if pid not in protected_pids and pid not in seen_pids:
                try:
                    proc = psutil.Process(pid)
                    proc.terminate()
                    seen_pids.add(pid)
                    nonlocal closed_any
                    closed_any = True
                except Exception:
                    pass
    win32gui.EnumWindows(enum_handler, None)

    if closed_any:
        speak("All other visible applications have been closed.")
    else:
        speak("No other visible applications were running.")






def Leave_me_alone():
    # List of target programs (case-insensitive matching)
    target_programs = [
        'chrome.exe', 'brave.exe', 'msedge.exe', 'firefox.exe',
        'notepad.exe', 'notepad++.exe', 'copilot.exe', 'winword.exe', 'excel.exe'  # Add more if needed
    ]

    closed_any = False

    for proc in psutil.process_iter(['pid', 'name']):
        try:
            proc_name = proc.info['name'].lower()
            if proc_name in [t.lower() for t in target_programs]:
                proc.terminate()
                closed_any = True
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass

    if closed_any:
        speak("Specified programs have been closed.")
    else:
        speak("None of the specified programs were running.")






def describe_myFolder():
    desktop_path = os.path.join(os.path.expanduser("~"), 'demo')
    if os.path.exists(desktop_path):
        items = os.listdir(desktop_path)
        if items:
            speak("Your desktop contains the following items:")
            for item in items:
                item_path = os.path.join(desktop_path, item)
                if os.path.isdir(item_path):
                    speak(f"Folder: {item}")
                else:
                    speak(f"File: {item}")
        else:
            speak("Your desktop is empty.")
    else:
        speak("I couldn't find your desktop folder.")




def describe_screen():
    try:
        # take screenshot
        img = ImageGrab.grab()
        # run OCR
        text = pytesseract.image_to_string(img)
        if text.strip():
            speak("On your screen, I can see:")
            speak(text[:500])  # read first few hundred chars
        else:
            speak("I couldn't recognize any text on the screen.")
    except Exception as e:
        speak(f"Error describing screen: {e}")

def open_cmd():
    try:
        subprocess.Popen("cmd")
        speak("Opened Command Prompt.")
    except Exception:
        speak("Couldn't open Command Prompt.")

def open_explorer(path=None):
    try:
        if path:
            subprocess.Popen(["explorer", path])
            speak(f"Opened File Explorer at {path}.")
        else:
            subprocess.Popen("explorer")
            speak("Opened File Explorer.")
    except Exception:
        speak("Couldn't open File Explorer.")

def open_task_manager():
    try:
        subprocess.Popen("taskmgr")
        speak("Opened Task Manager.")
    except Exception:
        speak("Couldn't open Task Manager.")


def shutdown_pc():
    os.system("shutdown /s /t 1")
    speak("Shutting down the computer.")

def restart_pc():
    os.system("shutdown /r /t 1")
    speak("Restarting the computer.")

def lock_pc():
    try:
        ctypes.windll.user32.LockWorkStation()
        speak("Computer locked.")
    except Exception:
        speak("Couldn't lock the computer.")

#-------------------------------------------------------------
# Start from user's home directory
current_path = os.path.expanduser("~")

def set_current_path(new_path):
    """Set current_path to an absolute folder path, if it exists."""
    global current_path
    if os.path.isdir(new_path):
        current_path = new_path
        speak(f"Current folder set to {new_path}.")
    else:
        speak(f"The path {new_path} does not exist or is not a folder.")



def go_up_one_folder():
    """Move up to the parent folder of current_path."""
    global current_path
    parent = os.path.dirname(current_path)
    if os.path.isdir(parent) and parent != current_path:
        current_path = parent
        speak(f"Moved up to {parent}.")
    else:
        speak("Cannot move up any further.")

def tell_current_path():
    """Speak out the current_path."""
    speak(f"You are now in: {current_path}.")

def describe_current_directory():
    """Describe what's in current_path, and if many, ask how many to list."""
    try:
        items = os.listdir(current_path)
        folders = [item for item in items if os.path.isdir(os.path.join(current_path, item))]
        files = [item for item in items if os.path.isfile(os.path.join(current_path, item))]

        speak(f"In {current_path}: {len(folders)} folder(s) and {len(files)} file(s).")

        # Folders first
        if len(folders) > 6:
            speak(f"There are {len(folders)} folders. How many should I list?")
            number_text = listen()
            try:
                number = int(number_text)
            except ValueError:
                number = 6  # fallback
            number = max(1, min(number, len(folders)))
        else:
            number = len(folders)

        if folders:
            speak(f"Listing first {number} folder(s):")
            for idx, folder in enumerate(folders[:number], start=1):
                speak(f"{idx}. {folder}")
        else:
            speak("No folders found.")

        # Same for files
        if len(files) > 6:
            speak(f"There are {len(files)} files. How many should I list?")
            number_text = listen()
            try:
                number = int(number_text)
            except ValueError:
                number = 6
            number = max(1, min(number, len(files)))
        else:
            number = len(files)

        if files:
            speak(f"Listing first {number} file(s):")
            for idx, file in enumerate(files[:number], start=1):
                speak(f"{idx}. {file}")
        else:
            speak("No files found.")

    except Exception as e:
        speak(f"Couldn't read the folder: {e}")





import re
import tkinter as tk
from tkinter import simpledialog

# number words mapping
NUMBER_WORDS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
    "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18,
    "nineteen": 19, "twenty": 20
}

CONTROL_WORDS = {"list folders", "list folder", "list"}

# Global current path (replace with your own default)
current_path = os.path.expanduser("~")

def popup_input(prompt="Type your answer:"):
    """
    Shows a simple input box and returns the user's input in lowercase.
    """
    root = tk.Tk()
    root.withdraw()
    answer = simpledialog.askstring(title="VoiceDesk Assistant", prompt=prompt)
    root.destroy()
    return answer.strip().lower() if answer else ""

def listen_with_keyboard_fallback(prompt=None):
    """
    Listens to user voice input; if fails, uses popup input.
    """
    if prompt:
        speak(prompt)
    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source, timeout=5)
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower().strip()
    except (sr.UnknownValueError, sr.RequestError, sr.WaitTimeoutError):
        speak("Didn't catch that. A popup input box will appear — please type your answer and press OK.")
        return popup_input()

def extract_number_from_phrase(phrase):
    """
    Extracts a number from a phrase:
    - digits: "choose 4"
    - number words: "choose four"
    - single letter: "a" → 1, "b" → 2
    """
    phrase = phrase.lower().strip()
    if phrase in CONTROL_WORDS:
        return None

    words = phrase.split()
    for word in words:
        if word.isdigit():
            return int(word)
        if word in NUMBER_WORDS:
            return NUMBER_WORDS[word]

    # single letter: a=1, b=2...
    if len(words) == 1 and words[0].isalpha() and len(words[0]) == 1:
        index = ord(words[0][0]) - ord('a') + 1
        if 1 <= index <= 26:
            return index

    return None

def clean_name_phrase(phrase):
    """
    Removes 'folder name' or 'name' prefix.
    """
    for prefix in ["folder name", "name"]:
        if phrase.startswith(prefix):
            return phrase[len(prefix):].strip()
    return phrase

def confirm_choice(chosen_folder):
    """
    Asks the user for confirmation (yes/no).
    """
    speak(f"Did you mean folder: {chosen_folder}? Yes or no.")
    confirmation = listen_with_keyboard_fallback()
    return confirmation in ("yes", "y", "yeah")

def go_to_folder(first_response=None):
    """
    Main logic to select folder by voice, letter, number, or popup.
    """
    global current_path

    try:
        folders = [f for f in os.listdir(current_path) if os.path.isdir(os.path.join(current_path, f))]
        folder_count = len(folders)

        if folder_count == 0:
            speak("No folders found here.")
            return

        speak(f"There are {folder_count} folders here. "
              f"Say the folder name with prefix 'folder name', number, or say 'list folders' to hear them. "
              f"Or say 'input box' to type by keyboard.")

        while True:
            response = (first_response or listen_with_keyboard_fallback()).lower().strip()
            first_response = None

            if not response:
                speak("Didn't get that. Try again.")
                continue

            if response == "input box":
                speak("Input box is appearing. Please type the folder name, number, or say 'list folders'.")
                response = popup_input()
                if not response:
                    speak("Didn't get any input. Try again.")
                    continue

            if response in CONTROL_WORDS or response in ("show folders", "show folder"):
                if folder_count > 6:
                    speak(f"There are {folder_count} folders. How many should I list?")
                    count_response = listen_with_keyboard_fallback()
                    if count_response == "input box":
                        speak("Input box is appearing. Please type the number.")
                        count_response = popup_input()

                    num_to_list = extract_number_from_phrase(count_response) or 6
                else:
                    num_to_list = folder_count

                speak(f"Listing first {num_to_list} folders:")
                for idx, folder in enumerate(folders[:num_to_list], 1):
                    speak(f"{idx}: {folder}")
                speak("Now say folder name with prefix 'folder name', or its number.")
                continue

            if response.startswith("folder name") or response.startswith("name"):
                folder_query = clean_name_phrase(response)
                matches = [f for f in folders if folder_query in f.lower()]
                if matches:
                    chosen_folder = matches[0]
                    if confirm_choice(chosen_folder):
                        current_path = os.path.join(current_path, chosen_folder)
                        speak(f"Moved into folder: {chosen_folder}")
                        return
                    else:
                        speak("Cancelled. Say again.")
                else:
                    speak(f"No folder found matching: {folder_query}")
                continue

            # Try to extract number from phrase
            number = extract_number_from_phrase(response)
            if number is not None and 1 <= number <= folder_count:
                chosen_folder = folders[number - 1]
                if confirm_choice(chosen_folder):
                    current_path = os.path.join(current_path, chosen_folder)
                    speak(f"Moved into folder: {chosen_folder}")
                    return
                else:
                    speak("Cancelled. Say again.")
                continue

            # Exact match (case-insensitive)
            matches = [f for f in folders if f.lower() == response]
            if not matches:
                # partial match
                matches = [f for f in folders if response in f.lower()]

            if matches:
                chosen_folder = matches[0]
                if confirm_choice(chosen_folder):
                    current_path = os.path.join(current_path, chosen_folder)
                    speak(f"Moved into folder: {chosen_folder}")
                    return
                else:
                    speak("Cancelled. Say again.")
            else:
                speak(f"No folder found matching: {response}")

    except Exception as e:
        speak(f"Error: {e}")






# ------------------------------------------------------------

def main():
    speak("Welcome to VoiceDesk. Say your command.")
    home = os.path.expanduser("~")
    while True:
        command = listen()
        if not command:
            continue
        if "list files" in command:
            list_files(home)
        elif "create folder" in command:
            name = command.replace("create folder", "").strip()
            if name:
                create_folder(os.path.join(home, name))
            else:
                speak("Say the folder name.")
        elif "delete" in command:
            name = command.replace("delete", "").strip()
            if name:
                delete_item(os.path.join(home, name))
            else:
                speak("Say what to delete.")
        elif "rename" in command:
            speak("Say current name.")
            old = listen()
            speak("Say new name.")
            new = listen()
            if old and new:
                rename_item(os.path.join(home, old), os.path.join(home, new))
            else:
                speak("Invalid names.")
        elif "read file" in command:
            name = command.replace("read file", "").strip()
            if name:
                read_file(os.path.join(home, name))
            else:
                speak("Say the file name.")
        elif "open" in command:
            app = command.replace("open", "").strip()
            open_app(app)
        elif "close" in command or "exit" in command:
            app = command.replace("close", "").replace("exit", "").strip()
            if app:
                close_app(app)
            else:
                speak("Say the app name.")
        elif "search" in command:
            query = command.replace("search", "").strip()
            if query:
                web_search(query)
            else:
                speak("Say your search query.")
                
        elif "terminate all" in command:
            close_visible_apps_except_assistant()
            
        elif "describe my folder" in command:
            describe_myFolder()
                
        elif "describe screen" in command:
            describe_screen()


        elif "leave me alone" in command:
             Leave_me_alone()      

        elif "open command prompt" in command or "open cmd" in command:
            open_cmd()
        elif "open explorer" in command:
            open_explorer()
        elif "open task manager" in command:
            open_task_manager()
        elif "shutdown" in command:
            shutdown_pc()
        elif "restart" in command:
            restart_pc()
        elif "lock computer" in command:
            lock_pc()


        #-------------------------------------------
        elif "go to folder" in command:
            name_part = command.replace("go to folder", "").strip()
            if name_part:
                go_to_folder(first_response=name_part)
            else:
                go_to_folder()



        elif "set current path to" in command:
            path = command.replace("set current path to", "").strip()
            if path:
                set_current_path(path)
            else:
                speak("Please say the full path.")

        elif "go up" in command or "move up" in command:
            go_up_one_folder()

        elif "where am i" in command or "current path" in command:
            tell_current_path()

        elif "describe current folder" in command or "list files here" in command:
            describe_current_directory()
        #-------------------------------------------



        elif "describe current folder" in command or "what is in this folder" in command:
           describe_current_directory()
            
             
                
        elif command in ("quit", "bye bye", "bye", "get lost", "bye-bye", "goodbye"):
            speak("Goodbye! Have a productive day!.")
            break
        else:
            speak("Sorry, I don't know how to do that yet.")

if __name__ == "__main__":
    main()
