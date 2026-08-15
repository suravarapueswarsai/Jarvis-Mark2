from skills.apps import open_notepad, open_chrome, open_calculator
from skills.system_info import get_time, get_date, get_battery, get_cpu, get_ram
from skills.web import search_google
from skills.pc_control import open_downloads, open_documents, open_desktop, lock_pc
from skills.memory import remember, recall, remember_fact, recall_facts, forget_fact

def route(command):
    command = command.lower().strip()

    if "search google for" in command:
        return search_google(command.split("search google for", 1)[1].strip())
    if command.startswith("google for"):
        return search_google(command.replace("google for", "", 1).strip())

    if "open notepad" in command or "open note pad" in command:
        return open_notepad()
    if "open chrome" in command or "open google chrome" in command:
        return open_chrome()
    if "open calculator" in command or "open calc" in command:
        return open_calculator()

    if "open downloads" in command or "open download folder" in command:
        return open_downloads()
    if "open documents" in command or "open document folder" in command:
        return open_documents()
    if "open desktop" in command or "open my desktop" in command:
        return open_desktop()

    if command.startswith("remember that "):
        fact = command.replace("remember that ", "", 1).strip()
        return remember_fact(fact) if fact else "I didn't hear anything to remember."
    if command in ["what do you remember", "what do you remember about me",
                   "show my memories", "show what you remember"]:
        return recall_facts()
    if command.startswith("forget that "):
        fact = command.replace("forget that ", "", 1).strip()
        return forget_fact(fact) if fact else "I didn't hear which memory to forget."

    if command.startswith("remember my name is "):
        name = command.replace("remember my name is ", "", 1).strip()
        return remember("name", name) if name else "I didn't hear your name."
    if command in ["what is my name", "what's my name", "do you remember my name"]:
        return recall("name")

    if ("what time" in command or "current time" in command or
            "tell me the time" in command or command == "time"):
        return f"The time is {get_time()}."
    if ("what date" in command or "today's date" in command or
            "todays date" in command or "what day" in command or command == "date"):
        return f"Today is {get_date()}."
    if "battery" in command:
        return get_battery()
    if "cpu" in command or "processor" in command:
        return get_cpu()
    if ("ram usage" in command or "ram status" in command or "ram memory" in command or
            "memory usage" in command or "memory status" in command or
            "how much ram" in command or "how much memory" in command):
        return get_ram()

    if command in ["lock computer", "lock my computer", "lock pc", "lock my pc"]:
        return lock_pc()

    return "I don't know that command yet."
