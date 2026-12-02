# import os
# import re
# import sqlite3
# import webbrowser
# from playsound import playsound
# import eel      
# from Engine.command import speak
# from Engine.configeration import ASSISTANT_NAME
# import pywhatkit as kit
# from hugchat import hugchat


# connec = sqlite3.connect("jarvis.database")         # create database in jarvis.
# cursor = connec.cursor()

# # Playing Assistance voice Function :-- 

# @eel.expose     # Using this @eel.expose methode , we can access its bellowing function in any where...  
# def  playAssistantVoice():
#     music_directory = "watchinfrontend\\Assects\\audio\\sounds.mp3"
#     playsound(music_directory)
    



# def openCommand(query):
#     query = query.replace(ASSISTANT_NAME, "").replace("open", "").strip().lower()

#     # if query != "":
#     #     speak("Opening " + query)
#     #     os.system(f"start {query}")
#     # else:
#     #     speak("Not detected..")

#     app_name = query.strip()

#     if app_name !="":

#         try:                # this try / catch form we use for the database problem handling..  
#             cursor.execute('SELECT PATH FROM sys_command WHERE name IN (?)', (app_name,))
#             results = cursor.fetchall()

#             if len(results) != 0:
#                 speak(f"Opening {query}")
#                 os.startfile(results[0][0])

#             elif len(results) == 0:
#                 cursor.execute('SELECT url FROM web_command WHERE name IN (?)', (app_name,))
#                 results = cursor.fetchall()

#                 if len(results) != 0:
#                     speak(f"Opening {query}")
#                     webbrowser.open(results[0][0])

#                 else:
#                     speak(f"Opening {query}")
#                     try:
#                         os.system(f'start {query}')
#                     except:
#                         speak("not found")

#         except:
#             speak("some thing went wrong")


# def PlayYoutube(query):
#     search_term = extract_yt_term(query)
#     if search_term:
#         speak("Playing " + search_term + " on YouTube")
#         kit.playonyt(search_term)
#     else:
#         speak("I couldn't understand the request.")

# def extract_yt_term(command):
#     pattern = r'play\s+(.*?)\s+on\s+youtube'
#     match = re.search(pattern, command, re.IGNORECASE)
#     return match.group(1) if match else None


# # chatbot 
# # def chatBot (query):
# #     user_input = query.lower()
# #     chatbot = hugchat.ChatBot(cookie_path="Engine\cookies.json")
# #     id = chatbot.new_conversation()
# #     chatbot.change_conversation(id)
# #     response = chatbot.chat(user_input)
# #     print(response)
# #     return response


# import os
# import re
# import sqlite3
# import webbrowser
# from playsound import playsound
# import eel      
# from Engine.command import speak
# from Engine.configeration import ASSISTANT_NAME
# import pywhatkit as kit
# from hugchat import hugchat

# # Connect to the database
# connec = sqlite3.connect("jarvis.database")
# cursor = connec.cursor()

# # Play Assistant Voice
# @eel.expose
# def playAssistantVoice():
#     music_directory = "watchinfrontend\\Assects\\audio\\sounds.mp3"
#     playsound(music_directory)

# # Open apps, websites, or commands
# def openCommand(query):
#     query = query.replace(ASSISTANT_NAME, "").replace("open", "").strip().lower()
#     app_name = query

#     if app_name:
#         try:
#             cursor.execute('SELECT PATH FROM sys_command WHERE name = ?', (app_name,))
#             result = cursor.fetchone()

#             if result:
#                 speak(f"Opening {query}")
#                 os.startfile(result[0])

#             else:
#                 cursor.execute('SELECT url FROM web_command WHERE name = ?', (app_name,))
#                 result = cursor.fetchone()

#                 if result:
#                     speak(f"Opening {query}")
#                     webbrowser.open(result[0])

#                 else:
#                     speak(f"Opening {query}")
#                     try:
#                         os.system(f'start {query}')
#                     except Exception:
#                         speak("Could not find the application or website.")

#         except Exception as e:
#             print(f"Database error: {e}")
#             speak("Something went wrong while accessing the database.")

# # Play a video on YouTube
# def PlayYoutube(query):
#     search_term = extract_yt_term(query)
#     if search_term:
#         speak(f"Playing {search_term} on YouTube")
#         kit.playonyt(search_term)
#     else:
#         speak("I couldn't understand the YouTube request.")

# # Extract search term for YouTube
# def extract_yt_term(command):
#     pattern = r'play\s+(.*?)\s+on\s+youtube'
#     match = re.search(pattern, command, re.IGNORECASE)
#     return match.group(1) if match else None

# (Optional) Chatbot functionality - Uncomment if needed
# def chatBot(query):
#     user_input = query.lower()
#     chatbot = hugchat.ChatBot(cookie_path="Engine\\cookies.json")
#     conv_id = chatbot.new_conversation()
#     chatbot.change_conversation(conv_id)
#     response = chatbot.chat(user_input)
#     print(response)
#     return response


import os
import re
import sqlite3
import webbrowser
from playsound import playsound
import eel
from Engine.command import speak
from Engine.configeration import ASSISTANT_NAME
import pywhatkit as kit

# Connect to SQLite database
connec = sqlite3.connect("jarvis.database")
cursor = connec.cursor()

@eel.expose
def playAssistantVoice():
    music_directory = "watchinfrontend\\Assects\\audio\\sounds.mp3"
    try:
        playsound(music_directory)
    except Exception as e:
        print(f"[Sound Error]: {e}")

def openCommand(query):
    query = query.replace(ASSISTANT_NAME, "").replace("open", "").strip().lower()

    try:
        cursor.execute('SELECT PATH FROM sys_command WHERE name = ?', (query,))
        result = cursor.fetchone()

        if result:
            speak(f"Opening {query}")
            os.startfile(result[0])
            return

        cursor.execute('SELECT url FROM web_command WHERE name = ?', (query,))
        result = cursor.fetchone()

        if result:
            speak(f"Opening {query}")
            webbrowser.open(result[0])
            return

        speak(f"Opening {query}")
        os.system(f'start {query}')

    except Exception as e:
        print(f"[DB/Command Error]: {e}")
        speak("Could not find or open that application or website.")

def PlayYoutube(query):
    term = extract_yt_term(query)
    if term:
        speak(f"Playing {term} on YouTube")
        kit.playonyt(term)
    else:
        speak("I couldn't understand the YouTube request.")

def extract_yt_term(command):
    pattern = r'play\s+(.*?)\s+on\s+youtube'
    match = re.search(pattern, command, re.IGNORECASE)
    return match.group(1) if match else None

