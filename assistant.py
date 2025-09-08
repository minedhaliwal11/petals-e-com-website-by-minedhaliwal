import speech_recognition as sr
import datetime
import pyttsx3

engine = pyttsx3.init('espeak')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(text):
    """
    Converts text to speech.
    """
    engine.say(text)
    engine.runAndWait()

def listen_for_command():
    """
    Listens for a command from the user and returns it as text.
    """
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\\n")
    except Exception as e:
        print("Say that again please...")
        return "None"
    return query

def process_command(command):
    """
    Processes the command and returns a response.
    """
    if command is None:
        return "I didn't catch that. Please try again."

    command = command.lower()
    if 'hello' in command:
        return "Hello! How can I help you?"
    elif 'time' in command:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        return f"The current time is {now}"
    elif 'goodbye' in command:
        return "Goodbye!"
    else:
        return "I am sorry, I don't understand that command."

if __name__ == "__main__":
    while True:
        command = listen_for_command()
        response = process_command(command)
        speak(response)
        if 'goodbye' in command.lower():
            break
