import speech_recognition as sr
import pyaudio
from DT.date import *
from DT.time import tiMe
from orbanalysis import *
from execution_code import facerecognition

#gui
import tkinter as tk
from tkinter import *



def audio_reader():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)

        announcer("please say something...")
        audio = r.listen(source)
        try:
            str_1 = r.recognize_google(audio)
            final_str = "You have said: \n" + str_1
            print(final_str)
            announcer(final_str)


        except:
            announcer("please try again")
            print("ERROR :")

        captures_str = str_1
        if captures_str is None:
            exit()
        if "date" in captures_str:
            date()
        if "time" in captures_str:
            tiMe()
        if "currency" in captures_str or "denomination" in captures_str or "note" in captures_str:
            currency_detection()
        if "face" in captures_str or "who" in captures_str:
            facerecognition()

root = tk.Tk()

root.geometry("1200x1000")
root.title("virtual eye gui")

label = tk.Label(root, text="Virtual Eye GUI", font=('Arial', 58))
label.pack(padx=40, pady=40)


button = tk.Button(root, text='Start Program!', font=('Arial', 40),command = audio_reader)
button.pack()

dialog_title = "QUIT"
dialog_text = "Are you sure want to close?"
root.configure(background="sky blue")


root.mainloop()


#end


