from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.uix.image import Image
from kivy.uix.scrollview import ScrollView
from instructions import txt_instruction, txt_test1, txt_test2, txt_test3, txt_sits
txt_sits
from ruffier import test
# age = 7
name = ""
Window.size = (375, 812)
p1, p2, p3 = 0, 0, 0
black = (0, 0, 0, 1)
wrait = (1, 1, 1, 1)
class InstrScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        instr = Label(text=txt_instruction, color = wrait, outline_color = black, outline_width = 2, size_hint = (1, 0.3), halign = "center")
        lbl1 = Label(text='Введите имя:', halign='right', color = wrait, outline_color = black, outline_width = 2)
        fon = Image(source = 'scale_1200.jpg',fit_mode = "fill", size = Window.size)
        self.add_widget(fon)
        self.in_name = TextInput(multiline=False, foreground_color = black, background_color = (1, 1, 1, 1), background_normal = "")
        lbl2 = Label(text='Введите возраст:', halign='right', color = wrait, outline_color = black, outline_width = 2)
        self.in_age = TextInput(text='7', multiline=False, foreground_color = black, background_color = (1, 1, 1, 1), background_normal = "")
        self.btn = Button(text='Начать', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5}, background_color = (1, 1, 1, 1), background_normal = '', color = black)
        self.btn.on_press = self.next
        line1 = BoxLayout(size_hint=(0.8, None), height='30sp')
        line2 = BoxLayout(size_hint=(0.8, None), height='30sp')
        line1.add_widget(lbl1)
        line1.add_widget(self.in_name)
        line2.add_widget(lbl2)
        line2.add_widget(self.in_age)
        outer = BoxLayout(orientation='vertical', padding=8, spacing=8)
        outer.add_widget(instr)
        outer.add_widget(line1)
        outer.add_widget(line2)
        outer.add_widget(self.btn)
        self.add_widget(outer)
    def next(self):
        global name
        global age
        age = self.in_age.text
        age = int(age)
        name = self.in_name.text
        self.manager.current = 'pulse1'
class PulseScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
    
        instr = Label(text=txt_test1, color = wrait, outline_color = black, outline_width = 2)
        fon = Image(source = 'scale_1200.jpg',fit_mode = "fill", size = Window.size)
        self.add_widget(fon)
        
        line = BoxLayout(size_hint=(0.8, None), height='30sp')
        lbl_result = Label(text='Введите результат:', halign='right', color = wrait, outline_color = black, outline_width = 2)
        self.in_result = TextInput(text='0', multiline=False, foreground_color = black, background_color = (1, 1, 1, 1), background_normal = "")
    
        line.add_widget(lbl_result)
        line.add_widget(self.in_result)
        self.btn = Button(text='Продолжить', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5},
         background_color = (1, 1, 1, 1), background_normal = '', color = black)
        self.btn.on_press = self.next
        outer = BoxLayout(orientation='vertical', padding=8, spacing=8)
        outer.add_widget(instr)
        outer.add_widget(line)
        outer.add_widget(self.btn)
        self.add_widget(outer)
    def next(self):
        global p1
        p1 = int(self.in_result.text)
        self.manager.current = 'sits'
class CheckSits(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        fon = Image(source = 'scale_1200.jpg',fit_mode = "fill", size = Window.size)
        self.add_widget(fon)
        instr = Label(text=txt_sits, color = wrait, outline_color = black, outline_width = 2)
        self.btn = Button(text='Продолжить', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5},
        background_color = (1, 1, 1, 1), background_normal = '', color = black)
        self.btn.on_press = self.next
        outer = BoxLayout(orientation='vertical', padding=8, spacing=8)
        outer.add_widget(instr)
        outer.add_widget(self.btn)
        self.add_widget(outer)
        
    def next(self):
        self.manager.current = 'pulse2'
class PulseScr2(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        fon = Image(source = 'scale_1200.jpg',fit_mode = "fill", size = Window.size)
        self.add_widget(fon)
        instr = Label(text=txt_test3, color = wrait, outline_color = black, outline_width = 2)
        line1 = BoxLayout(size_hint=(0.8, None), height='30sp')
        lbl_result1 = Label(text='Результат:', halign='right',
        color = wrait, outline_color = black, outline_width = 2)
        self.in_result1 = TextInput(text='0', multiline=False, foreground_color = black,
        background_color = (1, 1, 1, 1), background_normal = "")
        line1.add_widget(lbl_result1)
        line1.add_widget(self.in_result1)
        line2 = BoxLayout(size_hint=(0.8, None), height='30sp')
        lbl_result2 = Label(text='Результат после \n отдыха:', halign='right', color = wrait,
        outline_color = black, outline_width = 2)
        self.in_result2 = TextInput(text='0', multiline=False, foreground_color = black,
        background_color = (1, 1, 1, 1), background_normal = "")
        line2.add_widget(lbl_result2)
        line2.add_widget(self.in_result2)
        self.btn = Button(text='Завершить', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5},
        background_color = (1, 1, 1, 1), background_normal = '', color = black)
        self.btn.on_press = self.next
        outer = BoxLayout(orientation='vertical', padding=8, spacing=8)
        outer.add_widget(instr)
        outer.add_widget(line1)
        outer.add_widget(line2)
        outer.add_widget(self.btn)
        self.add_widget(outer)       
    def next(self):
        global p2, p3
        p2 = int(self.in_result1.text)
        p3 = int(self.in_result2.text)
        self.manager.current = 'result'
class Result(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        fon = Image(source = 'scale_1200.jpg',fit_mode = "fill", size = Window.size)
        self.add_widget(fon)
        self.outer = BoxLayout(orientation='vertical', padding=8, spacing=8)
        self.instr = Label(text = '', color = wrait, outline_color = black, outline_width = 2)
        
        self.bat = Button(text='Завершить', size_hint=(0.3, 0.2), pos_hint={'center_x': 0.5}, 
        background_color = (1, 1, 1, 1), background_normal = '', color = black)
        self.outer.add_widget(self.instr)
        self.add_widget(self.outer)
        self.on_enter = self.before
    def before(self):
        global name
        self.instr.text = name + '\n' + test(p1, p2, p3, age)
class HeartCheck(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(InstrScr(name='instr'))
        sm.add_widget(PulseScr(name='pulse1'))
        sm.add_widget(CheckSits(name='sits'))
        sm.add_widget(PulseScr2(name='pulse2'))
        sm.add_widget(Result(name='result'))  
        return sm
app = HeartCheck()
app.run()
