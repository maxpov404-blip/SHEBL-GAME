from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle, Ellipse
from kivy.clock import Clock
from random import randint

class Game(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.score = 0
        self.player_x = 0.5
        self.obstacles = []
        self.speed = 4
        self.over = False
        self.hud = Label(text="SHEBL 3D  |  SCORE: 0",
                         size_hint=(1,None), height=60,
                         pos_hint={"top":1})
        self.add_widget(self.hud)
        self.left = Button(text="◀", size_hint=(.2,.12),
                           pos_hint={"x":.05,"y":.03})
        self.right = Button(text="▶", size_hint=(.2,.12),
                            pos_hint={"right":.95,"y":.03})
        self.add_widget(self.left)
        self.add_widget(self.right)
        self.left.bind(on_press=lambda x: self.move(-.08))
        self.right.bind(on_press=lambda x: self.move(.08))
        Clock.schedule_interval(self.update, 1/60)

    def move(self, d):
        if not self.over:
            self.player_x = max(.08,min(.92,self.player_x+d))

    def update(self, dt):
        if self.over or not self.width:
            return
        self.score += 1
        if randint(1,35)==1:
            self.obstacles.append([randint(10,90)/100, .85])
        self.canvas.clear()
        with self.canvas:
            Color(.04,.05,.12)
            Rectangle(pos=self.pos,size=self.size)
            Color(.08,.2,.3)
            Rectangle(pos=(self.width*.2,0),size=(self.width*.6,self.height))
            Color(.1,.8,1)
            Ellipse(pos=(self.width*self.player_x-22,self.height*.15),
                    size=(44,44))
            Color(1,.2,.1)
            for o in self.obstacles:
                o[1] -= self.speed*dt
                Rectangle(pos=(self.width*o[0]-18,self.height*o[1]),
                          size=(36,36))
                if abs(o[0]-self.player_x)<.07 and abs(o[1]-.15)<.06:
                    self.over=True
            self.obstacles=[o for o in self.obstacles if o[1]>-.1]
        self.hud.text=f"SHEBL 3D  |  SCORE: {self.score}"
        if self.over:
            self.hud.text=f"GAME OVER  |  SCORE: {self.score}"

class SheblApp(App):
    def build(self):
        return Game()

SheblApp().run()
