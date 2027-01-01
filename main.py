import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.graphics import Color, RoundedRectangle

Window.clearcolor = (0.05, 0.05, 0.25, 1)
AMABARA = [(0.9,0.2,0.2,1),(1,0.6,0,1),(0.9,0.85,0,1),(0,0.75,0.3,1),(0,0.7,0.9,1),(0.2,0.3,0.95,1),(0.65,0.2,0.9,1),(0.95,0.35,0.7,1),(0.5,0.35,0.15,1),(0.2,0.85,0.75,1),(0.55,0.85,0.2,1),(0.95,0.5,0.5,1)]

class Akabuto(Button):
    def __init__(self, ibara, **kwargs):
        super().__init__(**kwargs)
        self.ibara = ibara
        self.background_normal = ""
        self.background_color = (0, 0, 0, 0)
        self.bind(pos=self.shushanya, size=self.shushanya)
    def shushanya(self, *args):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*self.ibara)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[16])

def clavierKora(fonction):
    clavier = GridLayout(cols=3, spacing=8, size_hint_y=0.3)
    for d in ["1","2","3","4","5","6","7","8","9","C","0","<"]:
        ibara = (0.85,0.2,0.2,1) if d in ["C","<"] else (0.15,0.25,0.55,1)
        kb = Akabuto(ibara, text=d, font_size=26)
        kb.bind(on_press=lambda x, d=d: fonction(d))
        clavier.add_widget(kb)
    return clavier

def urugeroKora(fonction):
    u = BoxLayout(orientation="horizontal", spacing=8, size_hint_y=0.09)
    for i, izina, ibara in [(1,"Vyoroheje",(0,0.75,0.3,1)),(2,"Hagati",(1,0.6,0,1)),(3,"Bigoye",(0.9,0.15,0.15,1))]:
        b = Akabuto(ibara, text=izina, font_size=18)
        b.bind(on_press=lambda x, i=i: fonction(i))
        u.add_widget(b)
    return u

def subiraKora(app):
    b = Akabuto((0.85,0.2,0.2,1), text="Subira menu", font_size=20, size_hint_y=0.09)
    b.bind(on_press=lambda x: app.fungura("menu"))
    return b

class MenuScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", padding=35, spacing=14)
        layout.add_widget(Label(text="*** DON BADIAN ***", font_size=36, color=(1,0.85,0,1)))
        amabuto = [
            ("KINA", (0,0.75,0.3,1), lambda x: app.funguraTora(False)),
            ("ABAKINYI 2", (1,0.6,0,1), lambda x: app.funguraTora(True)),
            ("MEMORY", (0.65,0.2,0.9,1), lambda x: app.fungura("memory")),
            ("QUIZ", (0,0.45,0.95,1), lambda x: app.fungura("quiz")),
            ("X O", (0.9,0.35,0.7,1), lambda x: app.fungura("xo")),
            ("SNAKE", (0,0.6,0.2,1), lambda x: app.fungura("snake")),
            ("KWIRUKA", (0.95,0.5,0,1), lambda x: app.fungura("kwiruka")),
        ]
        for izina, ibara, fonction in amabuto:
            b = Akabuto(ibara, text=izina, font_size=27, size_hint_y=0.13)
            b.bind(on_press=fonction)
            layout.add_widget(b)
        self.add_widget(layout)

class ToraScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.urugeroMax = 100
        self.amahirweStart = 7
        self.abakinyi2 = False
        layout = BoxLayout(orientation="vertical", padding=20, spacing=10)
        layout.add_widget(Label(text="KINA", font_size=32, color=(1,0.85,0,1), size_hint_y=0.07))
        layout.add_widget(urugeroKora(self.hitamwo))
        self.inyishu = Label(text="", font_size=24, size_hint_y=0.12)
        layout.add_widget(self.inyishu)
        self.hagati = Label(text="", font_size=20, color=(0.6,0.9,1,1), size_hint_y=0.06)
        layout.add_widget(self.hagati)
        self.wanditseLabel = Label(text="---", font_size=36, color=(1,0.85,0,1), size_hint_y=0.08)
        layout.add_widget(self.wanditseLabel)
        layout.add_widget(clavierKora(self.kanda))
        tora = Akabuto((0,0.75,0.3,1), text="TORA", font_size=28, size_hint_y=0.09)
        tora.bind(on_press=self.tora)
        layout.add_widget(tora)
        hepfo = BoxLayout(orientation="horizontal", spacing=8, size_hint_y=0.09)
        inama = Akabuto((0.95,0.75,0,1), text="Inama", font_size=20)
        inama.bind(on_press=self.inama)
        hepfo.add_widget(inama)
        hepfo.add_widget(subiraKora(app))
        layout.add_widget(hepfo)
        self.add_widget(layout)
        self.tangura()
    def hitamwo(self, u):
        self.urugeroMax, self.amahirweStart = [(50,7),(100,7),(1000,10)][u-1]
        self.tangura()
    def tangura(self):
        self.umubare = random.randint(1, self.urugeroMax)
        self.amahirwe = self.amahirweStart
        self.uto = 1
        self.unini = self.urugeroMax
        self.wanditse = ""
        self.yarangiye = False
        self.wanditseLabel.text = "---"
        self.arikoAhisha = self.abakinyi2
        if self.abakinyi2:
            self.inyishu.text = "Umukinyi wa 1:\nhisha umubare 1-" + str(self.urugeroMax)
        else:
            self.inyishu.text = "Tora umubare 1-" + str(self.urugeroMax)
        self.yerekana()
    def yerekana(self):
        self.hagati.text = "Hagati ya " + str(self.uto) + " na " + str(self.unini) + "  " + "#" * self.amahirwe
    def inama(self, instance):
        if not self.yarangiye and not self.arikoAhisha:
            self.wanditse = str((self.uto + self.unini) // 2)
            self.wanditseLabel.text = self.wanditse
    def kanda(self, d):
        if d == "C":
            self.wanditse = ""
        elif d == "<":
            self.wanditse = self.wanditse[:-1]
        elif len(self.wanditse) < 4:
            self.wanditse = self.wanditse + d
        self.wanditseLabel.text = self.wanditse if self.wanditse else "---"
    def tora(self, instance):
        if self.yarangiye or not self.wanditse:
            return
        ugutoro = int(self.wanditse)
        self.wanditse = ""
        self.wanditseLabel.text = "---"
        if ugutoro < 1 or ugutoro > self.urugeroMax:
            self.inyishu.text = "Andika 1-" + str(self.urugeroMax)
            return
        if self.arikoAhisha:
            self.umubare = ugutoro
            self.arikoAhisha = False
            self.inyishu.text = "Umukinyi wa 2, ni wewe!"
            return
        if ugutoro == self.umubare:
            self.yarangiye = True
            self.inyishu.text = "*** WATSINZE! ***"
            return
        if ugutoro < self.umubare:
            self.uto = max(self.uto, ugutoro + 1)
            ubutumwa = "Umubare ni munini"
        else:
            self.unini = min(self.unini, ugutoro - 1)
            ubutumwa = "Umubare ni muto"
        self.amahirwe = self.amahirwe - 1
        self.yerekana()
        if self.amahirwe == 0:
            self.yarangiye = True
            self.inyishu.text = "Watsinzwe\nUmubare wari " + str(self.umubare)
        else:
            self.inyishu.text = ubutumwa

class MemoryScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation="vertical", padding=20, spacing=12)
        layout.add_widget(Label(text="MEMORY", font_size=32, color=(1,0.85,0,1), size_hint_y=0.08))
        layout.add_widget(urugeroKora(self.hitamwo))
        self.inyishu = Label(text="", font_size=22, size_hint_y=0.08)
        layout.add_widget(self.inyishu)
        self.grid = GridLayout(cols=4, spacing=10, size_hint_y=0.55)
        layout.add_widget(self.grid)
        layout.add_widget(subiraKora(app))
        self.add_widget(layout)
        self.tangura(8, 4)
    def hitamwo(self, u):
        pairs, cols = [(6,3),(8,4),(12,4)][u-1]
        self.tangura(pairs, cols)
    def tangura(self, pairs, cols):
        self.pairs = pairs
        self.amakarata = []
        for i in range(1, pairs + 1):
            self.amakarata = self.amakarata + [i, i]
        random.shuffle(self.amakarata)
        self.yafunguye = []
        self.yabonetse = 0
        self.incuro = 0
        self.arikoAraba = True
        self.grid.cols = cols
        self.grid.clear_widgets()
        self.amabuto = []
        for i in range(len(self.amakarata)):
            b = Akabuto(AMABARA[self.amakarata[i]-1], text=str(self.amakarata[i]), font_size=34)
            b.bind(on_press=lambda x, i=i: self.fungura(i))
            self.amabuto.append(b)
            self.grid.add_widget(b)
        self.inyishu.text = "Ibuka amakarata!"
        Clock.schedule_once(self.hisha, 3)
    def hisha(self, dt):
        self.arikoAraba = False
        for b in self.amabuto:
            b.text = "?"
            b.ibara = (0.15, 0.25, 0.55, 1)
            b.shushanya()
        self.inyishu.text = "Rondera abiri asa! Incuro: 0"
    def fungura(self, i):
        if self.arikoAraba or len(self.yafunguye) == 2 or i in self.yafunguye:
            return
        if self.amabuto[i].text != "?":
            return
        self.amabuto[i].text = str(self.amakarata[i])
        self.amabuto[i].ibara = AMABARA[self.amakarata[i]-1]
        self.amabuto[i].shushanya()
        self.yafunguye.append(i)
        if len(self.yafunguye) == 2:
            self.incuro = self.incuro + 1
            a, b = self.yafunguye
            if self.amakarata[a] == self.amakarata[b]:
                self.yabonetse = self.yabonetse + 1
                self.yafunguye = []
                if self.yabonetse == self.pairs:
                    self.inyishu.text = "*** WATSINZE! *** Incuro: " + str(self.incuro)
                else:
                    self.inyishu.text = "Vyiza! Incuro: " + str(self.incuro)
            else:
                self.inyishu.text = "Ntibisa! Incuro: " + str(self.incuro)
                Clock.schedule_once(self.funga, 0.8)
    def funga(self, dt):
        for i in self.yafunguye:
            self.amabuto[i].text = "?"
            self.amabuto[i].ibara = (0.15, 0.25, 0.55, 1)
            self.amabuto[i].shushanya()
        self.yafunguye = []

class QuizScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        layout = BoxLayout(orientation="vertical", padding=20, spacing=10)
        layout.add_widget(Label(text="QUIZ", font_size=32, color=(1,0.85,0,1), size_hint_y=0.07))
        layout.add_widget(urugeroKora(self.hitamwo))
        self.inyishu = Label(text="", font_size=21, size_hint_y=0.08)
        layout.add_widget(self.inyishu)
        self.ikibazo = Label(text="", font_size=46, color=(1,0.85,0,1), size_hint_y=0.11)
        layout.add_widget(self.ikibazo)
        self.wanditseLabel = Label(text="---", font_size=34, size_hint_y=0.07)
        layout.add_widget(self.wanditseLabel)
        layout.add_widget(clavierKora(self.kanda))
        hepfo = BoxLayout(orientation="horizontal", spacing=8, size_hint_y=0.09)
        subiza = Akabuto((0,0.75,0.3,1), text="SUBIZA", font_size=26)
        subiza.bind(on_press=self.subiza)
        hepfo.add_widget(subiza)
        hepfo.add_widget(subiraKora(app))
        layout.add_widget(hepfo)
        self.add_widget(layout)
        self.tangura(10)
        Clock.schedule_interval(self.igiheGenda, 1)
    def hitamwo(self, u):
        self.tangura([10, 50, 100][u-1])
    def tangura(self, urugero):
        self.urugero = urugero
        self.amanota = 0
        self.ibikwiye = 0
        self.ibibazo = 0
        self.igihe = 60
        self.yarangiye = False
        self.wanditse = ""
        self.wanditseLabel.text = "---"
        self.ikibazoGishasha()
    def ikibazoGishasha(self):
        a = random.randint(1, self.urugero)
        b = random.randint(1, self.urugero)
        op = random.choice(["+", "-", "x"])
        if op == "+":
            self.inyishuYukuri = a + b
        elif op == "-":
            if b > a:
                a, b = b, a
            self.inyishuYukuri = a - b
        else:
            b = random.randint(1, 10)
            self.inyishuYukuri = a * b
        self.ikibazo.text = str(a) + " " + op + " " + str(b) + " = ?"
        self.yerekana("Subiza!")
    def yerekana(self, ubutumwa):
        self.inyishu.text = ubutumwa + "\nAmanota: " + str(self.amanota) + "  " + str(self.ibikwiye) + "/" + str(self.ibibazo) + "  Igihe: " + str(self.igihe)
    def igiheGenda(self, dt):
        if self.yarangiye or self.app.sm.current != "quiz":
            return
        self.igihe = self.igihe - 1
        if self.igihe == 0:
            self.yarangiye = True
            self.ikibazo.text = "*** BIRANGIYE ***"
            self.yerekana("Amanota: " + str(self.amanota))
        else:
            self.yerekana("Subiza!")
    def kanda(self, d):
        if d == "C":
            self.wanditse = ""
        elif d == "<":
            self.wanditse = self.wanditse[:-1]
        elif len(self.wanditse) < 5:
            self.wanditse = self.wanditse + d
        self.wanditseLabel.text = self.wanditse if self.wanditse else "---"
    def subiza(self, instance):
        if self.yarangiye or not self.wanditse:
            return
        igisubizo = int(self.wanditse)
        self.wanditse = ""
        self.wanditseLabel.text = "---"
        self.ibibazo = self.ibibazo + 1
        if igisubizo == self.inyishuYukuri:
            self.ibikwiye = self.ibikwiye + 1
            self.amanota = self.amanota + 20
            ubutumwa = "Vyiza! +20"
        else:
            ubutumwa = "Sivyo, vyari " + str(self.inyishuYukuri)
        self.ikibazoGishasha()
        self.yerekana(ubutumwa)
class XOScreen(Screen):
    IMIRYANGO = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.amanotaX = 0
        self.amanotaO = 0
        layout = BoxLayout(orientation="vertical", padding=20, spacing=14)
        layout.add_widget(Label(text="X O", font_size=36, color=(1,0.85,0,1), size_hint_y=0.08))
        self.inyishu = Label(text="", font_size=23, size_hint_y=0.1)
        layout.add_widget(self.inyishu)
        self.grid = GridLayout(cols=3, spacing=10, size_hint_y=0.52)
        layout.add_widget(self.grid)
        hepfo = BoxLayout(orientation="horizontal", spacing=8, size_hint_y=0.09)
        tangura = Akabuto((0,0.45,0.95,1), text="Tangura bushasha", font_size=20)
        tangura.bind(on_press=lambda x: self.tangura())
        hepfo.add_widget(tangura)
        hepfo.add_widget(subiraKora(app))
        layout.add_widget(hepfo)
        self.add_widget(layout)
        self.tangura()
    def tangura(self):
        self.ikibanza = [""] * 9
        self.yarangiye = False
        self.grid.clear_widgets()
        self.amabuto = []
        for i in range(9):
            b = Akabuto((0.15,0.25,0.55,1), text="", font_size=60)
            b.bind(on_press=lambda x, i=i: self.kina(i))
            self.amabuto.append(b)
            self.grid.add_widget(b)
        self.yerekana("Ni wewe X!")
    def yerekana(self, ubutumwa):
        self.inyishu.text = ubutumwa + "\nWewe X: " + str(self.amanotaX) + "  Telefone O: " + str(self.amanotaO)
    def shira(self, i, ikimenyetso):
        self.ikibanza[i] = ikimenyetso
        self.amabuto[i].text = ikimenyetso
        if ikimenyetso == "X":
            self.amabuto[i].ibara = (0, 0.75, 0.3, 1)
        else:
            self.amabuto[i].ibara = (0.9, 0.2, 0.2, 1)
        self.amabuto[i].shushanya()
    def uwatsinze(self):
        for a, b, c in self.IMIRYANGO:
            if self.ikibanza[a] != "" and self.ikibanza[a] == self.ikibanza[b] == self.ikibanza[c]:
                return self.ikibanza[a]
        if "" not in self.ikibanza:
            return "banganya"
        return None
    def rangiza(self, uwatsinze):
        self.yarangiye = True
        if uwatsinze == "X":
            self.amanotaX = self.amanotaX + 1
            self.yerekana("*** WATSINZE! ***")
        elif uwatsinze == "O":
            self.amanotaO = self.amanotaO + 1
            self.yerekana("Telefone yatsinze!")
        else:
            self.yerekana("Mwanganya!")
    def kina(self, i):
        if self.yarangiye or self.ikibanza[i] != "":
            return
        self.shira(i, "X")
        uwatsinze = self.uwatsinze()
        if uwatsinze:
            self.rangiza(uwatsinze)
        else:
            self.yerekana("Telefone iratekereza...")
            Clock.schedule_once(self.telefone, 0.6)
    def rondera(self, ikimenyetso):
        for imyanya in self.IMIRYANGO:
            ivyashizwe = [self.ikibanza[x] for x in imyanya]
            if ivyashizwe.count(ikimenyetso) == 2 and ivyashizwe.count("") == 1:
                return imyanya[ivyashizwe.index("")]
        return None
    def telefone(self, dt):
        if self.yarangiye:
            return
        aho = self.rondera("O")
        if aho is None:
            aho = self.rondera("X")
        if aho is None and self.ikibanza[4] == "":
            aho = 4
        if aho is None:
            ubusa = [i for i in range(9) if self.ikibanza[i] == ""]
            aho = random.choice(ubusa)
        self.shira(aho, "O")
        uwatsinze = self.uwatsinze()
        if uwatsinze:
            self.rangiza(uwatsinze)
        else:
            self.yerekana("Ni wewe X!")

class SnakeScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        layout = BoxLayout(orientation="vertical", padding=20, spacing=10)
        layout.add_widget(Label(text="SNAKE", font_size=32, color=(1,0.85,0,1), size_hint_y=0.07))
        self.inyishu = Label(text="", font_size=22, size_hint_y=0.06)
        layout.add_widget(self.inyishu)
        self.grid = GridLayout(cols=10, spacing=3, size_hint_y=0.45)
        layout.add_widget(self.grid)
        self.amabuto = []
        for i in range(100):
            b = Akabuto((0.1,0.15,0.35,1), text="")
            self.amabuto.append(b)
            self.grid.add_widget(b)
        hejuru = BoxLayout(orientation="horizontal", size_hint_y=0.08)
        hejuru.add_widget(Label(text=""))
        b = Akabuto((0,0.45,0.95,1), text="^", font_size=30)
        b.bind(on_press=lambda x: self.hindura(0, -1))
        hejuru.add_widget(b)
        hejuru.add_widget(Label(text=""))
        layout.add_widget(hejuru)
        hagati = BoxLayout(orientation="horizontal", spacing=8, size_hint_y=0.08)
        for izina, dx, dy in [("<",-1,0),("v",0,1),(">",1,0)]:
            b = Akabuto((0,0.45,0.95,1), text=izina, font_size=30)
            b.bind(on_press=lambda x, dx=dx, dy=dy: self.hindura(dx, dy))
            hagati.add_widget(b)
        layout.add_widget(hagati)
        hepfo = BoxLayout(orientation="horizontal", spacing=8, size_hint_y=0.08)
        tangura = Akabuto((0,0.75,0.3,1), text="Tangura bushasha", font_size=20)
        tangura.bind(on_press=lambda x: self.tangura())
        hepfo.add_widget(tangura)
        hepfo.add_widget(subiraKora(app))
        layout.add_widget(hepfo)
        self.add_widget(layout)
        self.tangura()
        Clock.schedule_interval(self.genda, 0.35)
    def tangura(self):
        self.inzoka = [(5,5), (4,5), (3,5)]
        self.icyerekezo = (1, 0)
        self.amanota = 0
        self.yarangiye = False
        self.shiraIvyokurya()
        self.inyishu.text = "Amanota: 0"
        self.shushanya()
    def shiraIvyokurya(self):
        while True:
            self.ivyokurya = (random.randint(0,9), random.randint(0,9))
            if self.ivyokurya not in self.inzoka:
                break
    def hindura(self, x, y):
        if (x, y) != (-self.icyerekezo[0], -self.icyerekezo[1]):
            self.icyerekezo = (x, y)
    def genda(self, dt):
        if self.yarangiye or self.app.sm.current != "snake":
            return
        umutwe = self.inzoka[0]
        mushasha = (umutwe[0] + self.icyerekezo[0], umutwe[1] + self.icyerekezo[1])
        if mushasha[0] < 0 or mushasha[0] > 9 or mushasha[1] < 0 or mushasha[1] > 9 or mushasha in self.inzoka:
            self.yarangiye = True
            self.inyishu.text = "Wapfuye! Amanota: " + str(self.amanota)
            return
        self.inzoka.insert(0, mushasha)
        if mushasha == self.ivyokurya:
            self.amanota = self.amanota + 10
            self.shiraIvyokurya()
        else:
            self.inzoka.pop()
        self.inyishu.text = "Amanota: " + str(self.amanota)
        self.shushanya()
    def shushanya(self):
        for i, b in enumerate(self.amabuto):
            x = i % 10
            y = i // 10
            if (x, y) == self.inzoka[0]:
                b.ibara = (0, 0.9, 0.3, 1)
            elif (x, y) in self.inzoka:
                b.ibara = (0, 0.6, 0.2, 1)
            elif (x, y) == self.ivyokurya:
                b.ibara = (0.95, 0.15, 0.15, 1)
            else:
                b.ibara = (0.1, 0.15, 0.35, 1)
            b.shushanya()

class KwirukaScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        try:
            self.meza = int(open("kwirukaMeza.txt").read())
        except:
            self.meza = 0
        layout = BoxLayout(orientation="vertical", padding=20, spacing=10)
        layout.add_widget(Label(text="KWIRUKA", font_size=32, color=(1,0.85,0,1), size_hint_y=0.07))
        self.inyishu = Label(text="", font_size=22, size_hint_y=0.1)
        layout.add_widget(self.inyishu)
        self.grid = GridLayout(cols=7, spacing=3, size_hint_y=0.48)
        layout.add_widget(self.grid)
        self.amabuto = []
        for i in range(70):
            b = Akabuto((0.1,0.15,0.35,1), text="")
            self.amabuto.append(b)
            self.grid.add_widget(b)
        hagati = BoxLayout(orientation="horizontal", spacing=10, size_hint_y=0.1)
        for izina, dx in [("<",-1),(">",1)]:
            b = Akabuto((0,0.45,0.95,1), text=izina, font_size=36)
            b.bind(on_press=lambda x, dx=dx: self.genda(dx))
            hagati.add_widget(b)
        layout.add_widget(hagati)
        hepfo = BoxLayout(orientation="horizontal", spacing=8, size_hint_y=0.09)
        tangura = Akabuto((0,0.75,0.3,1), text="Tangura bushasha", font_size=19)
        tangura.bind(on_press=lambda x: self.tangura())
        hepfo.add_widget(tangura)
        hepfo.add_widget(subiraKora(app))
        layout.add_widget(hepfo)
        self.add_widget(layout)
        self.tangura()
        Clock.schedule_interval(self.bigwa, 0.1)
    def tangura(self):
        self.x = 3
        self.ibintu = []
        self.amafaranga = []
        self.imbaraga = []
        self.amanota = 0
        self.ubuzima = 3
        self.ingabo = False
        self.gutinda = 0
        self.yarangiye = False
        self.igihe = 0
        self.yerekana()
        self.shushanya()
    def yerekana(self, ubutumwa=""):
        urugero = self.amanota // 100 + 1
        ingabo = " INGABO" if self.ingabo else ""
        self.inyishu.text = ubutumwa + "\nAmanota: " + str(self.amanota) + " Meza: " + str(self.meza) + "\nUbuzima: " + "<3 " * self.ubuzima + " Urugero: " + str(urugero) + ingabo
    def genda(self, dx):
        if self.yarangiye:
            return
        self.x = max(0, min(6, self.x + dx))
        self.gerageza()
        self.shushanya()
    def gerageza(self):
        if (self.x, 9) in self.amafaranga:
            self.amafaranga.remove((self.x, 9))
            self.amanota = self.amanota + 20
            self.yerekana("+20")
        for imbaraga in list(self.imbaraga):
            if imbaraga[0] == self.x and imbaraga[1] == 9:
                self.imbaraga.remove(imbaraga)
                if imbaraga[2] == "ingabo":
                    self.ingabo = True
                    self.yerekana("INGABO!")
                elif imbaraga[2] == "gutinda":
                    self.gutinda = 50
                    self.yerekana("BUHORO!")
                else:
                    self.ubuzima = min(self.ubuzima + 1, 5)
                    self.yerekana("+1 UBUZIMA!")
        if (self.x, 9) in self.ibintu:
            self.ibintu.remove((self.x, 9))
            if self.ingabo:
                self.ingabo = False
                self.yerekana("Ingabo yakurinze!")
            else:
                self.ubuzima = self.ubuzima - 1
                self.yerekana("Wagonganye!")
                if self.ubuzima == 0:
                    self.pfa()
    def bigwa(self, dt):
        if self.yarangiye or self.app.sm.current != "kwiruka":
            return
        if self.gutinda > 0:
            self.gutinda = self.gutinda - 1
        self.igihe = self.igihe + 1
        umuvuduko = max(4 - self.amanota // 150, 1)
        if self.gutinda > 0:
            umuvuduko = umuvuduko + 3
        if self.igihe < umuvuduko:
            return
        self.igihe = 0
        bishasha = []
        for x, y in self.ibintu:
            if y + 1 < 10:
                bishasha.append((x, y + 1))
            else:
                self.amanota = self.amanota + 10
        self.ibintu = bishasha
        self.amafaranga = [(x, y + 1) for x, y in self.amafaranga if y + 1 < 10]
        self.imbaraga = [(x, y + 1, t) for x, y, t in self.imbaraga if y + 1 < 10]
        if random.random() < 0.7:
            self.ibintu.append((random.randint(0,6), 0))
        if random.random() < 0.25:
            self.amafaranga.append((random.randint(0,6), 0))
        if random.random() < 0.08:
            ubwoko = random.choice(["ingabo", "gutinda", "ubuzima"])
            self.imbaraga.append((random.randint(0,6), 0, ubwoko))
        self.gerageza()
        if not self.yarangiye:
            self.yerekana()
        self.shushanya()
    def pfa(self):
        self.yarangiye = True
        if self.amanota > self.meza:
            self.meza = self.amanota
            try:
                open("kwirukaMeza.txt", "w").write(str(self.meza))
            except:
                pass
        self.inyishu.text = "*** BIRANGIYE ***\nAmanota: " + str(self.amanota) + " Meza: " + str(self.meza)
    def shushanya(self):
        amabaraImbaraga = {"ingabo": (0,0.85,0.95,1), "gutinda": (0.65,0.2,0.9,1), "ubuzima": (0.95,0.35,0.7,1)}
        for i, b in enumerate(self.amabuto):
            x = i % 7
            y = i // 7
            ibara = (0.1, 0.15, 0.35, 1)
            if (x, y) in self.amafaranga:
                ibara = (1, 0.85, 0, 1)
            for ix, iy, ubwoko in self.imbaraga:
                if ix == x and iy == y:
                    ibara = amabaraImbaraga[ubwoko]
            if (x, y) in self.ibintu:
                ibara = (0.95, 0.15, 0.15, 1)
            if x == self.x and y == 9:
                if self.yarangiye:
                    ibara = (0.95, 0.15, 0.15, 1)
                elif self.ingabo:
                    ibara = (0, 0.85, 0.95, 1)
                else:
                    ibara = (0, 0.9, 0.3, 1)
            b.ibara = ibara
            b.shushanya()

class DonBadianApp(App):
    def build(self):
        self.sm = ScreenManager()
        self.toraScreen = ToraScreen(self, name="tora")
        self.sm.add_widget(MenuScreen(self, name="menu"))
        self.sm.add_widget(self.toraScreen)
        self.sm.add_widget(MemoryScreen(self, name="memory"))
        self.sm.add_widget(QuizScreen(self, name="quiz"))
        self.sm.add_widget(XOScreen(self, name="xo"))
        self.sm.add_widget(SnakeScreen(self, name="snake"))
        self.sm.add_widget(KwirukaScreen(self, name="kwiruka"))
        return self.sm
    def fungura(self, izina):
        self.sm.current = izina
    def funguraTora(self, abakinyi2):
        self.toraScreen.abakinyi2 = abakinyi2
        self.toraScreen.tangura()
        self.sm.current = "tora"

DonBadianApp().run()
