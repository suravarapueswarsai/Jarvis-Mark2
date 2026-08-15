from core.speech import speak
from core.listener import listen
from core.router import route

def main():
    speak("Jarvis Mark Two is online.")
    while True:
        command = listen()
        if not command:
            continue
        if "exit" in command or "stop" in command:
            speak("Goodbye.")
            break
        if "hey jarvis" in command or "hello jarvis" in command:
            speak("Yes?")
            continue
        speak(route(command))

if __name__ == "__main__":
    main()
