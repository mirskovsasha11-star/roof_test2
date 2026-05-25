# программа с двумя экранами
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from instructions import txt_instruction, txt_test1, txt_test2, txt_test3, txt_sits
from ruffier import test
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.uix.scrollview import ScrollView

# Экран (объект класса Screen) - это виджет типа "макет" (Screen - наследник класса RelativeLayout).
# ScreenManager - это особый виджет, который делает видимым один из прописанных в нём экранов.

class FirstScr(Screen):
    def __init__(self, **Kwargs):
        super().__init__(**Kwargs) # имя экрана должно передаваться конструктору класса Screen
        self.btn = Button(text='Начать', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5})

        self.btn.on_press = self.next
        text = Label(text=txt_instruction)
        lbl1 = Label(text = "Введите имя:",halign = "right")
        self.in_name = TextInput(multiline=False)
        lbl2 = Label(text = "Введите возраст:",halign = "right")
        self.in_age = TextInput(multiline=False)

        line1 = BoxLayout(size_hint=(0.8, None), height = "30sp")
        line2 = BoxLayout(size_hint=(0.8, None), height = "30sp")

        line1.add_widget(lbl1)
        line1.add_widget(self.in_name)
        line2.add_widget(lbl2)
        line2.add_widget(self.in_age)

        outer = BoxLayout(orientation = 'vertical', padding = 8, spacing = 8)
        outer.add_widget(text)
        outer.add_widget(line1)
        outer.add_widget(line2)
        outer.add_widget(self.btn)
        self.add_widget(outer)

    def next(self):
        self.manager.transition.direction = 'left' # объект класса Screen имеет свойство manager 
                                                   # - это ссылка на родителя
        self.manager.current = 'second'

class SecondScr(Screen):
    def __init__(self, name='second'):
        super().__init__(name=name)
        self.btn = Button(text='Начать', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5})

        self.btn.on_press = self.next
        text = Label(text=txt_test1)
        lbl1 = Label(text = "Введите результат:",halign = "right")
        self.in_name = TextInput(multiline=False)

        line1 = BoxLayout(size_hint=(0.8, None), height = "30sp")

        line1.add_widget(lbl1)
        line1.add_widget(self.in_name)

        outer = BoxLayout(orientation = 'vertical', padding = 8, spacing = 8)
        outer.add_widget(text)
        outer.add_widget(line1)

        outer.add_widget(self.btn)
        self.add_widget(outer)

    def next(self):
        self.manager.transition.direction = 'left' # объект класса Screen имеет свойство manager 
                                                   # - это ссылка на родителя
        self.manager.current = 'third'

class ThirdScr(Screen):
    def __init__(self, name='third'):
        super().__init__(name=name)
        self.btn = Button(text='Начать', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5})

        self.btn.on_press = self.next
        text = Label(text=txt_test1)

        outer = BoxLayout(orientation = 'vertical', padding = 8, spacing = 8)
        outer.add_widget(text)
        outer.add_widget(self.btn)
        self.add_widget(outer)

    def next(self):
        self.manager.transition.direction = 'up' # объект класса Screen имеет свойство manager 
                                                   # - это ссылка на родителя
        self.manager.current = 'first'

class FourthScr(Screen):
    def __init__(self, name='third'):
        super().__init__(name=name)

class MyApp(App):
    def build(self):
        sm = ScreenManager()        
        sm.add_widget(FirstScr())
        sm.add_widget(SecondScr())
        sm.add_widget(ThirdScr())
        # будет показан FirstScr, потому что он добавлен первым. Это можно поменять вот так:
        # sm.current = 'second'
        return sm

app = MyApp()
app.run()
