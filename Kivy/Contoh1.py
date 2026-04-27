from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout

def tst():
    print('HELLO')
def tst1(event):
    print(event)

class MyApp(App):
    def build(self):
        txt = Label(text = 'This is a label')
        btn = Button(text = 'OK')
        btn.on_press = tst
        layout = BoxLayout()
        layout.add_widget(txt)
        layout.add_widget(btn)
        return layout

MyApp().run()