import json
from pathlib import Path

class VoiceManager:

    def __init__(self):
        self.languages = {
            "en": "English",
            "bn": "Bengali",
            "hi": "Hindi"
        }
        self.current_language = "hi"

    def set_language(self, language):
        if language in self.languages:
            self.current_language = language
            return True
        return False

    def get_language(self):
        return self.languages[self.current_language]

    def get_supported_languages(self):
        return self.languages

    def get_status(self):
        return {
            "language": self.current_language,
            "name": self.get_language(),
            "supported": list(self.languages.keys())
        }
