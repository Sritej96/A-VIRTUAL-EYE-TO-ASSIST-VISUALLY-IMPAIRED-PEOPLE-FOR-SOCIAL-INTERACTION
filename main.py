
from kivy.app import App
from kivy.uix.button import Button
from kivy.clock import Clock

import speech_recognition as sr
import threading

from DT.date import date
from DT.time import tiMe
from orbanalysis import currency_detection
from execution_code import facerecognition
from tts.announce import announcer


class VirtualEye(App):

    def build(self):

        btn = Button(
            text="Start Program",
            font_size="20sp",
            background_color=(0.1, 0.4, 0.8, 1),
            color=(1, 1, 1, 1),
            size_hint=(0.5, 0.2),
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )

        btn.bind(on_press=self.callback)

        return btn

    def callback(self, event):

        event.disabled = True

        threading.Thread(
            target=self.listen_command,
            daemon=True
        ).start()

    def listen_command(self):

        try:

            r = sr.Recognizer()

            with sr.Microphone() as source:

                announcer("Please say something")

                print("Listening...")

                r.adjust_for_ambient_noise(
                    source,
                    duration=1
                )

                audio = r.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=5
                )

            captures_str = r.recognize_google(
                audio
            ).lower()

            print("RECOGNIZED:", captures_str)

            if "date" in captures_str:

                print("DATE COMMAND DETECTED")
                date()

            elif "time" in captures_str:

                print("TIME COMMAND DETECTED")
                tiMe()

            elif any(word in captures_str for word in
                     ["currency", "denomination", "note", "money"]):

                print("CURRENCY COMMAND DETECTED")
                currency_detection()

            elif any(word in captures_str for word in
                     ["person", "who is this", "recognize"]):

                print("PERSON COMMAND DETECTED")
                facerecognition()

            else:

                print("COMMAND NOT RECOGNIZED")
                announcer(
                    "Command not recognized. Please try again"
                )

        except sr.WaitTimeoutError:

            announcer("I did not hear anything")

        except sr.UnknownValueError:

            announcer("Please try again")

        except sr.RequestError:

            announcer("Speech service is unavailable")

        except Exception as e:

            print("ERROR:", e)
            announcer("Something went wrong")

        finally:

            Clock.schedule_once(
                self.enable_button
            )

    def enable_button(self, dt):

        self.root.disabled = False


if __name__ == "__main__":

    VirtualEye().run()
