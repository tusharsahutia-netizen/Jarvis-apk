
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from datetime import datetime
import webbrowser

class Jarvis(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        self.output = Label(
            text="NAMASTE! MAIN JARVIS HOON",
            font_size="22sp"
        )
        layout.add_widget(self.output)

        self.input = TextInput(
            hint_text="Apna sawal likhen",
            multiline=False,
            size_hint_y=0.2
        )
        layout.add_widget(self.input)

        btn = Button(
            text="ASK JARVIS",
            size_hint_y=0.2
        )
        btn.bind(on_press=self.ask)
        layout.add_widget(btn)

        return layout

    def ask(self, instance):
        command = self.input.text.lower()

        if "time" in command or "samay" in command:
            answer = datetime.now().strftime("%I:%M %p")

        elif "date" in command:
            answer = datetime.now().strftime("%d-%m-%Y")

        elif "google" in command:
            answer = "Opening Google"
            webbrowser.open("https://google.com")

        elif "youtube" in command:
            answer = "Opening YouTube"
            webbrowser.open("https://youtube.com")

        elif "hello" in command:
            answer = "Hello Sir! I am Jarvis."

        else:
            answer = "I am Jarvis. How can I help you?"

        self.output.text = answer
        self.input.text = ""

if __name__ == "__main__":
    Jarvis().run()
