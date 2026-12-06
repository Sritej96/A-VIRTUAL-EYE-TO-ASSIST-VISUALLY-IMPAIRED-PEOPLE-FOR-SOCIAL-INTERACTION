import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate",150)

def announcer(myText):
    engine.say(myText)
    engine.runAndWait()