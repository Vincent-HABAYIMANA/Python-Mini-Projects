import pyttsx3
speaker = pyttsx3.init()
text = input( 'Type something for the computer to say:')
 
speaker.say(text)
speaker.runAndWait()
 
 #readme for this project start for installing pyttsx3 with pip install pyttsx3#
 