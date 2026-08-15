import subprocess
import os

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def open_notepad():
    subprocess.Popen("notepad.exe")
    return "Opening Notepad."

def open_chrome():
    try:
        if os.path.exists(CHROME_PATH):
            subprocess.Popen([CHROME_PATH])
            return "Opening Chrome."
        return "I couldn't find Chrome."
    except Exception as e:
        return f"Unable to open Chrome. {e}"

def open_calculator():
    subprocess.Popen("calc.exe")
    return "Opening Calculator."
