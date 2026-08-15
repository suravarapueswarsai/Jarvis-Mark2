import os
import subprocess

def open_downloads():
    path = os.path.join(os.path.expanduser("~"), "Downloads")
    if os.path.exists(path):
        os.startfile(path)
        return "Opening Downloads."
    return "I couldn't find your Downloads folder."

def open_documents():
    path = os.path.join(os.path.expanduser("~"), "Documents")
    if os.path.exists(path):
        os.startfile(path)
        return "Opening Documents."
    return "I couldn't find your Documents folder."

def open_desktop():
    try:
        os.startfile("shell:desktop")
        return "Opening Desktop."
    except Exception:
        return "I couldn't open your Desktop."

def lock_pc():
    subprocess.run(["rundll32.exe", "user32.dll,LockWorkStation"])
    return "Locking the computer."
