import turtle
ekran=turtle.Screen()
ekran.bgcolor("white")
ekran.setup(1200,1200) # genişlik ve yüksekliği ayarlamayı sağlar
def basla(x,y):
    kalem.goto(x,y)
    kalem.down() #maose ile çizmeyi sağlayan fonksiyon bu üç kod
def ciz(x,y):
    kalem.goto(x,y)
def bitir(x,y):
    kalem.up()
def artir():
    kalem.pensize(kalem.pensize()+10) # kalemin kalınlığını artıran fonk:
def sil():
    ekran.clear()
def kirmizi():
    kalem.color("red") #renk değiştirir

kalem=turtle.Turtle()
kalem.color("black")
kalem.pensize(20)
kalem.shape("circle")

ekran.listen()
ekran.onclick(basla) #fareye tıklanınca başla fonk. gider
kalem.ondrag(ciz) #fare sürüklenince ciz fonk. gider
kalem.onrelease(bitir) #mause bırakıncxa bitir fonk. gider
ekran.onkeypress(artir,"a")
ekran.onkeypress(sil,"c")
ekran.onkeypress(kirmizi,"space")




turtle.done()
