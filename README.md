
# 🗣️ VoiceDesk Assistant  

VoiceDesk Assistant is a lightweight Python desktop voice assistant  
that lets you control files, apps, reminders, notes, and more —  
using your voice or keyboard hotkeys.  

Supports both **online** speech recognition (Google Speech) and **offline** fallback (Vosk).  

---

## ✨ Features  
✅ Voice-controlled file and folder operations  
✅ Open/close apps by name  
✅ Google search from voice  
✅ Dictate notes to text files  
✅ Custom macros to automate tasks  
✅ Hotkey input box (Ctrl+Alt+I) for manual commands  
✅ Speak reminders and active window info  

---

## 🚀 Getting Started  

### 1️⃣ Clone the repository  
```bash
git clone https://github.com/hostaweba/blind.git
cd Blind
````

---

## 🎙️ Commands

### 🖥️ General

| You say                   | Assistant does                          |
| ------------------------- | --------------------------------------- |
| **help**                  | Speaks: list of what you can do         |
| **what window is active** | Speaks which window is currently active |

---

### 📂 File & Folder Operations

| You say                           | Assistant does                                    |
| --------------------------------- | ------------------------------------------------- |
| **list files**                    | Speaks top 10 files/folders from your home folder |
| **create folder Projects**        | Creates folder `Projects` in your home            |
| **delete test.txt**               | Asks confirmation; deletes `test.txt`             |
| **rename draft.txt to final.txt** | Renames `draft.txt` → `final.txt`                 |
| **read file notes.txt**           | Reads first \~300 characters of `notes.txt`       |

---

### 📦 Apps

| You say          | Assistant does                          |
| ---------------- | --------------------------------------- |
| **open notepad** | Tries to open Notepad                   |
| **close chrome** | Finds & closes running Chrome processes |

*(Replace with any other app name you have.)*

---

### 🌐 Web Search

| You say                      | Assistant does                              |
| ---------------------------- | ------------------------------------------- |
| **search Python decorators** | Opens Google search for "Python decorators" |
| **search weather tomorrow**  | Opens Google with your query                |

---

### 📝 Notes

| You say          | Assistant does                                                    |
| ---------------- | ----------------------------------------------------------------- |
| **dictate note** | Prompts: speak your note → saves as text file with timestamp name |

---

### ⏰ Reminders

| You say       | Assistant does                                                                                     |
| ------------- | -------------------------------------------------------------------------------------------------- |
| **remind me** | Asks: “What should I remind you?” (you answer) → then asks “When?” (e.g., `15:30`) → adds reminder |

*(Reminder runs in background and speaks when time matches.)*

---

### ⚡ Macros

| You say                      | Assistant does                                                              |
| ---------------------------- | --------------------------------------------------------------------------- |
| **start work save as macro** | Saves macro named "start work" to run commands: `open word`, `open browser` |
| **start work**               | Runs macro: opens Word & browser                                            |

*(You can define your own macros in `macros.py`.)*

---

### ❌ Exit

| You say     | Assistant does  |
| ----------- | --------------- |
| **quit**    | Exits assistant |
| **exit**    | Exits assistant |
| **goodbye** | Exits assistant |

---

## ⌨️ Keyboard Hotkey

At any time:
Press **Ctrl + Alt + I** → shows Tkinter input box → type a command manually.

Works for:

* `list files`
* `search something`
* `quit`
* or any voice command text.

