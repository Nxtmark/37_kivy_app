from kivy.app import App
from kivy.uix.label import Label
class A(App):
    def build(self):
        return Label(text='kivy')
A().run()