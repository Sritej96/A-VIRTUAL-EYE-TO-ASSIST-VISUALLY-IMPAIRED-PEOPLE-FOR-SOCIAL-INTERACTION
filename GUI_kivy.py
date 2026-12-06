from kivy.app import App
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
import speech_recognition as sr
from DT.date import *
from DT.time import tiMe
from orbanalysis import *
from execution_code import facerecognition


class VirtualEye(App):
    def build(self):
        # self.name = TextInput(background_color = "black",foregroundcolor = "white")
        btn = Button(text="Start Program", font_size="20sp",
                     background_color=(1, 1, 1, 1),
                     color=(1, 1, 0, 1),
                     size=(32, 32),
                     size_hint=(.2, .2),
                     pos=(300, 250))
        btn.bind(on_press=self.callback)
        return btn

    def callback(self, event):
        #announce.announcer("starting programme!")
        #captures_str =
        r = sr.Recognizer()
        final_str = ''
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source)

            announcer("please say something...")
            audio = r.listen(source)
            try:
                final_str = "You have said: \n" + r.recognize_google(audio)
                print(final_str)
                # announcer(final_str)
                # return final_str

            except:
                announcer("please try again")
                print("ERROR :")

        captures_str = final_str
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

    def audio_reader(self):
        r = sr.Recognizer()

        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source)

            announcer("please say something...")
            audio = r.listen(source)
            try:
                final_str = "You have said: \n" + r.recognize_google(audio)
                print(final_str)
                announcer(final_str)
                return final_str

            except:
                announcer("please try again")
                print("ERROR :")


root = VirtualEye()

root.run()
