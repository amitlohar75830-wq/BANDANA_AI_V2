import json
from pathlib import Path

from kivy.app import App
from kivy.lang import Builder
from kivy.utils import platform

APP_VERSION = "1.0.0"

KV = """
BoxLayout:
    orientation: "vertical"
    padding: 20
    spacing: 15

    canvas.before:
        Color:
            rgba: 0.035, 0.055, 0.10, 1
        Rectangle:
            pos: self.pos
            size: self.size

    Label:
        text: "[b]BANDANA AI[/b]"
        markup: True
        font_size: "32sp"
        color: 0.2, 0.8, 1, 1
        size_hint_y: 0.2

    Label:
        text: "Your Personal AI Assistant"
        font_size: "17sp"

    Label:
        id: status
        text: "System Ready"
        font_size: "18sp"
        color: 0.2, 1, 0.5

    TextInput:
        id: message
        hint_text: "Type your message..."
        multiline: False
        size_hint_y: 0.15

    Button:
        text: "START ASSISTANT"
        size_hint_y: 0.15
        on_release: app.start_assistant()

    Button:
        text: "VOICE ASSISTANT"
        size_hint_y: 0.15
        on_release: app.voice_assistant()

    Button:
        text: "APP VERSION"
        size_hint_y: 0.15
        on_release: app.show_version()
"""

class BandanaAI(App):

    def build(self):
        self.title = "BANDANA AI"
        return Builder.load_string(KV)

    def start_assistant(self):
        self.root.ids.status.text = "BANDANA AI is Ready!"

    def voice_assistant(self):
        self.root.ids.status.text = "Voice module setup pending"

    def show_version(self):
        self.root.ids.status.text = "Version " + APP_VERSION


if __name__ == "__main__":
    BandanaAI().run()
