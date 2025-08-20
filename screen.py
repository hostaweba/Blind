import win32gui
from speech import listen_with_google, start_background_listening

from speech_thread import speak
from logger import log

def describe_screen():
    """
    Speak out the title of the currently active window.
    """
    try:
        window = win32gui.GetForegroundWindow()
        title = win32gui.GetWindowText(window)
        if title:
            speak(f"The active window is: {title}.")
            log(f"Described active window: {title}")
        else:
            speak("I couldn't detect the active window.")
            log("Active window title was empty.")
    except Exception as e:
        speak("Sorry, there was an error describing the screen.")
        log(f"Error in describe_screen: {e}")

def list_open_windows():
    """
    (Optional) Speak titles of all open windows.
    """
    titles = []

    def enum_handler(hwnd, _):
        if win32gui.IsWindowVisible(hwnd):
            title = win32gui.GetWindowText(hwnd)
            if title:
                titles.append(title)

    try:
        win32gui.EnumWindows(enum_handler, None)
        if titles:
            speak("Here are the open windows:")
            for title in titles:
                speak(title)
            log(f"Listed open windows: {titles}")
        else:
            speak("No visible windows found.")
            log("No visible windows to list.")
    except Exception as e:
        speak("Could not list open windows.")
        log(f"Error in list_open_windows: {e}")
