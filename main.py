# import os           # import Operating System..

# import subprocess   # The subprocess module in Python is used to spawn new processes..

# import eel          # Eel is a Python library for making simple offline HTML/JS GUI apps.

# from Engine.features import *  # Since,maximum functions is needed to this features file in future..so this *(star operator)  will help us to direct imported.....
# from Engine.command import*
# eel.init("watchinfrontend")  # This locates the directory with frontend scripts.

# playAssistantVoice()


# subprocess.run(['start', 'msedge.exe', '--app=http://localhost:8000/index.html'], shell=True)  ## executes a command in the system's shell to open Microsoft Edge in app mode with a specified URL.


# eel.start('index.html', mode=None, host='localhost', block=True)


# import os
# import subprocess
# import eel

# # Importing necessary functions
# from Engine.features import playAssistantVoice
# from Engine.command import *  # For Eel-exposed functions like allCommands()

# # Initialize eel with frontend folder
# eel.init("watchinfrontend")

# # Play welcome voice
# try:
#     playAssistantVoice()
# except Exception as e:
#     print(f"[Error] playAssistantVoice failed: {e}")

# # Launch Edge manually in app mode
# try:
#     os.system("start msedge.exe --app=http://localhost:8000/index.html")
# except Exception as e:
#     print(f"[Error] Failed to open Edge: {e}")

# # Start eel server
# try:
#     eel.start('index.html', mode=None, host='localhost', block=True)
# except Exception as e:
#     print(f"[Error] Eel failed to start: {e}")

# import os           # For operating system interactions
# import subprocess   # To run external processes
# import eel          # For the frontend-backend communication
    
# from Engine.features import *  # Import all feature functions
# from Engine.command import *   # Import all command functions

# # Initialize the frontend folder
# eel.init("watchinfrontend")

# # Play assistant startup sound
# playAssistantVoice()

# # Open Microsoft Edge in app mode pointing to localhost
# subprocess.run(['start', 'msedge.exe', '--app=http://localhost:8000/index.html'], shell=True)

# # Start the Eel server
# eel.start('index.html', mode=None, host='localhost', block=True)


import os
import subprocess
import eel

from Engine.features import playAssistantVoice
from Engine.command import allCommands

# Initialize Eel frontend
eel.init("watchinfrontend")

# Play assistant startup sound
playAssistantVoice()

# Open Microsoft Edge in app mode (optional)
subprocess.run(['start', 'msedge.exe', '--app=http://localhost:8000/index.html'], shell=True)

# Start Eel server
eel.start('index.html', mode=None, host='localhost', block=False)

# Call your assistant after frontend loads
eel.sleep(1)
allCommands(1)  # This kicks off listening once interface is loaded
