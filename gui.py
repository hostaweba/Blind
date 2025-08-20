import tkinter as tk
from speech import listen_with_google, start_background_listening

from speech_thread import speak
from logger import log

input_window = None
entry_widget = None

def show_or_focus_input_box(root, process_command):
    global input_window, entry_widget
    if input_window and input_window.winfo_exists():
        input_window.deiconify()
        input_window.lift()
        input_window.attributes("-topmost", True)
        entry_widget.focus()

    else:
        input_window = tk.Toplevel(root)
        input_window.title("EchoDesk Input Box")
        input_window.geometry("500x120")
        input_window.attributes("-topmost", True)

        label = tk.Label(input_window, text="Type your command and press Enter:")
        label.pack(pady=5)

        entry_widget = tk.Entry(input_window, width=60)
        entry_widget.pack(pady=5)
        entry_widget.focus()

        def on_enter(event=None):
            cmd = entry_widget.get().strip()
            if cmd:
                log(f"User typed command: {cmd}")
                process_command(cmd)
            else:
                speak("You didn't type anything.")
            entry_widget.delete(0, tk.END)
            input_window.withdraw()

        # Bind Enter to run command
        entry_widget.bind("<Return>", on_enter)
        # Bind Escape to quickly close
        entry_widget.bind("<Escape>", lambda e: input_window.withdraw())

        # Ensure closing window just hides it instead of destroying
        input_window.protocol("WM_DELETE_WINDOW", lambda: input_window.withdraw())


