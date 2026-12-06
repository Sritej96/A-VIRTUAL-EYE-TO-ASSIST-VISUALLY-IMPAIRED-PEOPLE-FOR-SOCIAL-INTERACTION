from kivy.app import App
from kivy.uix.button import Button
import speech_recognition as sr

from DT.date import date
from DT.time import tiMe
from orbanalysis import currency_detection
from execution_code import facerecognition
from tts.announce import announcer
from DT.date import date

class VirtualEye(App):

    def build(self):

        btn = Button(
            text="Start Program",
            font_size="20sp",
            background_color=(1,1,1,1),
            color=(1,1,0,1),
            size=(32,32),
            size_hint=(.2,.2),
            pos=(300,250)
        )

        btn.bind(on_press=self.callback)

        return btn

    def callback(self,event):

        r=sr.Recognizer()

        with sr.Microphone() as source:

            announcer("Please say something")

            print("Listening...")

            r.adjust_for_ambient_noise(source)

            try:
                audio=r.listen(source,timeout=5,phrase_time_limit=5)

                captures_str=r.recognize_google(audio).lower()

                print("RECOGNIZED:",captures_str)

            except sr.WaitTimeoutError:

                announcer("I did not hear anything")
                return

            except sr.UnknownValueError:

                announcer("Please try again")
                return

            except sr.RequestError:

                announcer("Speech service is unavailable")
                return

            except Exception as e:

                print("Speech Error:",e)
                announcer("Please try again")
                return


        if "date" in captures_str:

            print("DATE COMMAND DETECTED")

            date()


        elif "time" in captures_str:

            print("TIME COMMAND DETECTED")

            tiMe()


        elif (
            "currency" in captures_str
            or "denomination" in captures_str
            or "note" in captures_str
        ):

            print("CURRENCY COMMAND DETECTED")

            currency_detection()



        elif "person" in captures_str:

            print("PERSON COMMAND DETECTED")

            facerecognition()


        else:

            print("COMMAND NOT RECOGNIZED")

            announcer("Command not recognized. Please try again")


if __name__=="__main__":

    VirtualEye().run()