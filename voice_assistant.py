import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os   # might use this later for paths
# note: I think threading was imported before but I don’t think we need it here? leaving it out for now.

# --- Voice Functions ---

def speak(msg):
    """Helper to make Jarvis talk back."""
    print(f"[Jarvis]: {msg}")  # Just printing for visibility
    # Not the most efficient to init every time, but works fine
    tts_engine = pyttsx3.init()
    tts_engine.say(msg)
    tts_engine.runAndWait()


def listen():
    """Grab audio from the mic and convert it to text using Google’s recognizer."""
    recog = sr.Recognizer()
    with sr.Microphone() as mic:
        print("Listening...")
        # adjusts for room noise – I remember without this it mishears everything
        recog.adjust_for_ambient_noise(mic)
        audio_input = recog.listen(mic)

    try:
        print("Recognizing...")
        heard = recog.recognize_google(audio_input).lower()
        print(f"You said: {heard}")
        return heard
    except sr.UnknownValueError:
        print("Didn't quite catch that...")
        return ""   # better to return empty string than None
    except sr.RequestError as err:
        print(f"Google Speech Recognition failed; {err}")
        return ""


# --- Main logic loop ---
def main():
    """Loop that keeps Jarvis running until we say goodbye."""
    speak("Hey there, I'm Jarvis. What can I do for you?")
    
    while True:
        user_cmd = listen()

        if "hello" in user_cmd:
            speak("Hi! How’s it going?")
        
        elif "time" in user_cmd:   # note: not just "what is the time"
            now_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"It is {now_time} right now.")
        
        elif "date" in user_cmd:
            today = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today is {today}")
        
        elif "your name" in user_cmd:
            speak("Well, I call myself Jarvis. You can rename me though if you like.")
        
        elif "how are you" in user_cmd:
            speak("Doing fine, thanks for asking. How about you?")
        
        elif "open youtube" in user_cmd:
            speak("Okay, opening YouTube...")
            webbrowser.open("https://youtube.com")
        
        elif "open google" in user_cmd:
            speak("Sure, firing up Google.")
            webbrowser.open("https://google.com")
        
        elif "open website" in user_cmd:
            # Probably fragile but works okay
            site_name = user_cmd.replace("open website", "").strip()
            if site_name:
                speak(f"Opening {site_name}")
                webbrowser.open(f"https://www.{site_name}.com")
            else:
                speak("Hmm, which website did you mean?")
        
        elif "search for" in user_cmd:
            topic = user_cmd.replace("search for", "").strip()
            if topic:
                try:
                    speak(f"Let me check Wikipedia for {topic}.")
                    result = wikipedia.summary(topic, sentences=2)
                    speak(result)
                except wikipedia.exceptions.PageError:
                    speak("Didn't find anything useful on that, sorry.")
                except wikipedia.exceptions.DisambiguationError:
                    speak("That’s a bit vague, can you be more specific?")
            else:
                speak("Search for what exactly?")
        
        elif "play music" in user_cmd:
            # Hardcoded path, probably needs updating on other machines
            music_file = r"C:\Users\rajku\Desktop\voice assistant\music.mp3"
            try:
                speak("Playing your music file...")
                webbrowser.open(music_file)  # opens with default player
            except Exception as err:
                print(f"Music error: {err}")
                speak("Hmm, couldn't play the music file.")
        
        elif any(bye in user_cmd for bye in ["exit", "bye", "goodbye"]):
            speak(" Goodbye. Have a great day!")
            break
        
        elif user_cmd:   # if we heard something but no match
            speak("Sorry, I didn’t quite get that. Wanna try again?")

        # else: just wait silently until something is heard


# --- Entrypoint ---
if __name__ == "__main__":
    main()
