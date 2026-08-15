import psutil
from datetime import datetime

def get_time():
    return datetime.now().strftime("%I:%M %p")

def get_date():
    return datetime.now().strftime("%A, %d %B %Y")

def get_battery():
    battery = psutil.sensors_battery()
    if battery is None:
        return "Battery information is not available."
    percent = int(battery.percent)
    return f"Battery is at {percent} percent" + (" and charging." if battery.power_plugged else ".")

def get_cpu():
    return f"CPU usage is {psutil.cpu_percent(interval=0.5)} percent."

def get_ram():
    memory = psutil.virtual_memory()
    return f"RAM usage is {memory.percent} percent. {memory.available / (1024 ** 3):.1f} GB is available."
