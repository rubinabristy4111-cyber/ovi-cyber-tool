from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class OviCyberApp(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        layout.add_widget(Label(
            text="OVI CYBER TOOL PRO",
            font_size=26
        ))

        layout.add_widget(Label(
            text="Android Security Toolkit",
            font_size=16
        ))

        btn = Button(
            text="Network Scanner",
            size_hint=(1, 0.2)
        )
        btn.bind(on_press=self.scan)
        layout.add_widget(btn)

        self.result = Label(
            text="Welcome to OVI Cyber Tool"
        )
        layout.add_widget(self.result)

        return layout

    def scan(self, instance):
        self.result.text = (
            "Scanner Demo Ready!\n"
            "Only test your own network."
        )


if __name__ == "__main__":
    OviCyberApp().run()

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class OviCyberApp(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        layout.add_widget(Label(
            text="OVI CYBER TOOL PRO",
            font_size=26
        ))

        layout.add_widget(Label(
            text="Android Security Toolkit",
            font_size=16
        ))

        btn = Button(
            text="Network Scanner",
            size_hint=(1, 0.2)
        )
        btn.bind(on_press=self.scan)
        layout.add_widget(btn)

        self.result = Label(
            text="Welcome to OVI Cyber Tool"
        )
        layout.add_widget(self.result)

        return layout

    def scan(self, instance):
        self.result.text = (
            "Scanner Demo Ready!\n"
            "Only test your own network."
        )


if __name__ == "__main__":
    OviCyberApp().run()
