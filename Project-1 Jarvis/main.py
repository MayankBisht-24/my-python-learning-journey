import sys
import webbrowser

import pyttsx3
import speech_recognition as sr


WAKE_NAME = "jarvis"


try:
    recognizer = sr.Recognizer()
    engine = pyttsx3.init()
except Exception as exc:
    print(f"Failed to initialize Jarvis: {exc}")
    sys.exit(1)


def speak(text: str) -> None:
    """Speak text aloud and print it for easier debugging."""
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()


def listen_for_command() -> str | None:
    """Capture audio from the microphone and return recognized text."""
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            print("Listening...")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
    except sr.WaitTimeoutError:
        return None
    except OSError:
        speak("I could not access the microphone.")
        return None

    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower().strip()
    except sr.UnknownValueError:
        speak("Sorry, I did not catch that.")
    except sr.RequestError:
        speak("Speech recognition service is unavailable right now.")

    return None


def open_website(url: str, label: str) -> None:
    webbrowser.open(url)
    speak(f"Opening {label}.")


def handle_command(command: str) -> bool:
    """Return False when the assistant should exit."""
    if WAKE_NAME in command:
        command = command.replace(WAKE_NAME, "").strip()

    if not command:
        speak("Yes, I am listening.")
        return True

    if "open youtube" in command:
        open_website("https://www.youtube.com", "YouTube")
        return True

    if "open google" in command:
        open_website("https://www.google.com", "Google")
        return True

    if "open github" in command:
        open_website("https://github.com", "GitHub")
        return True

    if "exit" in command or "quit" in command or "stop" in command:
        speak("Goodbye, Mayank.")
        return False

    speak("I can open YouTube, Google, or GitHub. You can also say exit.")
    return True


def main() -> None:
    speak("Hey Mayank, how may I help you?")

    while True:
        command = listen_for_command()
        if not command:
            continue

        if WAKE_NAME in command or any(word in command for word in ("open", "exit", "quit", "stop")):
            if not handle_command(command):
                break


if __name__ == "__main__":
    main()
