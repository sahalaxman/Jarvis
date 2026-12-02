# import pyttsx3          # library used for 'text to speak' any massege.....
# import speech_recognition as sr     # library used for speech recognition for users....
# import eel              # library is used to transfer and receive to those function, which will use to communicate the frontend & backend function's..
# import time
# query = ""  # define it globally to avoid reference issues





# def speak(text):       # function is used for speak the text prompt..       
#     engine = pyttsx3.init('sapi5')
#     voices = engine.getProperty('voices')
#     engine.setProperty('voice', voices[0].id)
#     engine.setProperty('rate', 150)
#     eel.DisplayMessage(text)
#     # print(voices)
#     engine.say(text)
    
#     engine.runAndWait()

# def command ():
#     speak("Hello this is JARVIS here..! how can i help u..") 

#     r = sr.Recognizer()

#     with sr.Microphone() as source:
#         # speak (", This is JARVIS here! , how can i help u")
#         print("listening.....")
#         eel.DisplayMessage("listening.....")
#         r.pause_threshold = 1       # The pause_threshold value is the number of seconds the system will take to recognize the voice after the user has completed their sentence.
#         r.adjust_for_ambient_noise(source)  #  Adjusts the energy threshold dynamically using audio from source (an AudioSource instance) to account for ambient noise

#         audio = r.listen(source, 10, 5)

#         try:                # if there has any exception....
#             print("recognising..")
#             eel.DisplayMessage("recognising..")
#             query = r.recognize_google(audio, language='eng-in')    # taking the languages in google for recognising.....
#             print(f"User Said: {query}")
#             eel.DisplayMessage(query)
#             time.sleep(2)
#             # speak(query)
            

#         except Exception as e:
#             print(f"[Error] Voice recognition failed: {e}")
#             return ""
        
#         return query.lower()
    
# #     text = command()


# # speak(text)


# # @eel.expose             # this expose methode is used to access main.js from command.py
# def allCommands(message=1):

#     if message == 1:
#         query = command()
#         print(query)

#     else:
#         query = message

#     if "open" in query:
#         # print("i run..")
#         from Engine.features import openCommand
#         openCommand(query)

#     elif "on youtube":
#         from Engine.features import PlayYoutube
#         PlayYoutube(query)

#     else:
#         print("not run")
#         # from Engine.features import chatBot
#         # chatBot(query)

#     eel.ShowHood()


# import pyttsx3  # for text-to-speech
# import speech_recognition as sr  # for speech recognition
# import eel  # to communicate with frontend
# import time

# query = ""  # Global query variable


# def speak(text):
#     engine = pyttsx3.init('sapi5')
#     voices = engine.getProperty('voices')
#     engine.setProperty('voice', voices[0].id)
#     engine.setProperty('rate', 150)
#     eel.DisplayMessage(text)
#     engine.say(text)
#     engine.runAndWait()


# def command():
#     global query
#     speak("Hello, this is JARVIS here! How can I help you?")
#     r = sr.Recognizer()

#     with sr.Microphone() as source:
#         print("Listening...")
#         eel.DisplayMessage("Listening...")
#         r.adjust_for_ambient_noise(source, duration=1)
#         try:
#             audio = r.listen(source, timeout=5, phrase_time_limit=5)
#             print("Recognizing...")
#             eel.DisplayMessage("Recognizing...")

#             query = r.recognize_google(audio, language='en-in')
#             print(f"User said: {query}")
#             eel.DisplayMessage(query)
#             time.sleep(1)

#         except sr.UnknownValueError:
#             print("Speech Recognition could not understand audio.")
#             eel.DisplayMessage("Sorry, I couldn't understand that.")
#             speak("Sorry, I couldn't understand what you said.")
#             return ""

#         except sr.RequestError as e:
#             print(f"Could not request results from Google Speech Recognition service; {e}")
#             eel.DisplayMessage("Speech recognition service is not available.")
#             speak("Speech recognition service is not available.")
#             return ""

#         except Exception as e:
#             print(f"[Error] Voice recognition failed: {e}")
#             eel.DisplayMessage("Voice recognition failed.")
#             speak("Something went wrong while listening.")
#             return ""

#         return query.lower()


# # @eel.expose  # Uncomment if you're exposing to frontend
# def allCommands(message=1):
#     global query

#     if message == 1:
#         query = command()
#         print(query)
#     else:
#         query = message

#     if "open" in query:
#         from Engine.features import openCommand
#         openCommand(query)

#     elif "on youtube" in query:
#         from Engine.features import PlayYoutube
#         PlayYoutube(query)

#     else:
#         print("No matching command found.")
#         eel.DisplayMessage("No matching command found.")
#         # Optionally, you can handle fallback chatbot interaction
#         # from Engine.features import chatBot
#         # chatBot(query)

#     eel.ShowHood()

import pyttsx3
import speech_recognition as sr
import eel
import time

query = ""

def speak(text):
    try:
        engine = pyttsx3.init('sapi5')
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)
        engine.setProperty('rate', 150)
        eel.DisplayMessage(text)
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"[Error in speak]: {e}")

def command():
    global query
    speak("Hello, this is JARVIS here! How can I help you?")
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            eel.DisplayMessage("Listening...")
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

        print("Recognizing...")
        eel.DisplayMessage("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
        eel.DisplayMessage(query)
        time.sleep(1)
        return query.lower()

    except sr.UnknownValueError:
        speak("Sorry, I couldn't understand what you said.")
        return ""

    except sr.RequestError as e:
        speak("Speech recognition service is down.")
        print(f"[SR RequestError]: {e}")
        return ""

    except Exception as e:
        speak("Something went wrong while listening.")
        print(f"[General SR Error]: {e}")
        return ""

@eel.expose
def allCommands(message=1):
    global query

    if message == 1:
        query = command()
        print(query)
    else:
        query = message

    if "open" in query:
        from Engine.features import openCommand
        openCommand(query)

    elif "on youtube" in query:
        from Engine.features import PlayYoutube
        PlayYoutube(query)

    else:
        print("No matching command found.")
        eel.DisplayMessage("No matching command found.")
        speak("I didn't understand that command.")
        # You can enable chatbot fallback here
        # from Engine.features import chatBot
        # chatBot(query)

    eel.ShowHood()


