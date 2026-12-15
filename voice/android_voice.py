from kivy.utils import platform

class AndroidVoice:

    def __init__(self):
        self.ready = False

    def speak(self, text, language="hi"):
        if platform != "android":
            return "Android device required"

        try:
            from jnius import autoclass

            PythonActivity = autoclass(
                "org.kivy.android.PythonActivity"
            )
            TextToSpeech = autoclass(
                "android.speech.tts.TextToSpeech"
            )
            Locale = autoclass("java.util.Locale")

            activity = PythonActivity.mActivity

            if not self.ready:
                self.tts = TextToSpeech(
                    activity, None
                )
                self.ready = True

            locales = {
                "hi": Locale("hi", "IN"),
                "bn": Locale("bn", "IN"),
                "en": Locale("en", "IN")
            }

            self.tts.setLanguage(locales.get(language))
            self.tts.speak(
                str(text), 0, None, "bandana_voice"
            )
            return "Speech requested"

        except Exception as error:
            return str(error)
