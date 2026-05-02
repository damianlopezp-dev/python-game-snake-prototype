import turtle
import time
import random

#configuracion ventana

posponer = 0.1              #velocidad de snake

wn = turtle.Screen()        #crea pantalla
wn.title('Snake')           #titulo pantalla
wn.bgcolor('#000000')       #color fondo
wn.setup(width=700, height=700)
wn.tracer(0)

#wn.mainloop()               #mantiene pantalla en loop cuando no hay while. --- poner al final --- 

#terreno de juego

arena = turtle.Turtle()
arena.color('yellow')
arena.penup()
arena.goto(-290,290)
arena.pendown()
arena.goto(290,290)
arena.goto(290,-290)
arena.goto(-290,-290)
arena.goto(-290,290)
arena.hideturtle()



#marcadores

score = 0
best = 0
att = 0
bonus = 9
bonusReset = 5                  #cuantos whiles para que el bonus decrezca
bonusStep = bonusReset
lastScore = 0
apples = 0
scoApp = 0
moves = 0

titulos = turtle.Turtle()
titulos.speed(0)
titulos.color('#00FF00')
titulos.penup()
titulos.hideturtle()
titulos.goto(-290,320)
titulos.write('Score:                 Best:             Attempts:', 
                move = False, align = "left", font = ("courier", 16, "normal"))
titulos.goto(-290,300)
titulos.write('Last Score:            Apples:           Score / Apple:', 
                move = False, align = "left", font = ("courier", 16, "normal"))

marcador = turtle.Turtle()
marcador.speed(0)
marcador.color('#00FF00')
marcador.penup()
marcador.hideturtle()

#definición de la cabeza

head = turtle.Turtle()
head.speed(0)
head.shape('square')
head.color('#FFFFFF')
head.penup()
head.goto(0,0)
head.direction = 'stop'

#cola

cue = []

#definición de la comida

food = turtle.Turtle()
food.speed(0)
food.shape('square')
food.color('#FF0000')
food.penup()
food.goto(0,100)

#Funciones

#giros

def arriba():
    global moves
    global att
    if head.direction == 'stop':
        att += 1
        updateScore()
    if head.direction != 'down':
        head.direction = 'up'
        moves += 1
                
def abajo():
    global moves
    global att
    if head.direction == 'stop':
        att += 1
        updateScore()
    if head.direction != 'up':
        head.direction = 'down'
        moves += 1
                
def izquierda():
    global moves
    global att
    if head.direction == 'stop':
        att += 1
        updateScore()
    if head.direction != 'right':
        head.direction = 'left'
        moves += 1
                
def derecha():
    global moves
    global att
    if head.direction == 'stop':
        att += 1
        updateScore()
    if head.direction != 'left':
        head.direction = 'right'
        moves += 1
                

#definicion de movimiento

def mov():
    if head.direction == 'up':
        y = head.ycor()
        head.sety(y + 20)
        
    if head.direction == 'down':
        y = head.ycor()
        head.sety(y - 20)
        
    if head.direction == 'left':
        x = head.xcor()
        head.setx(x - 20)
        
    if head.direction == 'right':
        x = head.xcor()
        head.setx(x + 20)

#actualiza marcadores

def updateScore():
    global score, best, att, lastScore, apples, scoApp

    marcador.clear()
    marcador.goto(-135,320)
    marcador.write('{}'.format(score), 
                    move = False, align = "right", font = ("courier", 16, "normal"))
    marcador.goto(50,320)
    marcador.write('{}'.format(best), 
                    move = False, align = "right", font = ("courier", 16, "normal"))
    marcador.goto(295,320)
    marcador.write('{}'.format(att), 
                    move = False, align = "right", font = ("courier", 16, "normal"))


    marcador.goto(-135,300)
    marcador.write('{}'.format(lastScore), 
                    move = False, align = "right", font = ("courier", 16, "normal"))
    marcador.goto(50,300)
    marcador.write('{}'.format(apples), 
                    move = False, align = "right", font = ("courier", 16, "normal"))
    marcador.goto(295,300)
    marcador.write('{}'.format(scoApp), 
                    move = False, align = "right", font = ("courier", 16, "normal"))

updateScore()
        

#teclado

wn.listen()
wn.onkeypress(arriba,'Up')
wn.onkeypress(abajo,'Down')
wn.onkeypress(izquierda,'Left')
wn.onkeypress(derecha,'Right')

while True:

    wn.update()
    
    #salida pantalla
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:

        for _ in range(7):
            head.color('red')
            wn.update()
            time.sleep(0.1)
            head.color('white')
            wn.update()
            time.sleep(0.1)
                        
        head.color('red')
        wn.update()
        time.sleep(1)
        head.color('white')
        head.goto(0,0)
        head.direction = 'stop'
        
        #mover fuera cola anterior
        for newSeg in cue:
            newSeg.goto(1000,1000)

        cue.clear()
        food.goto(0,100)
        updateScore()
        score = 0
        lastScore = 0
        apples = 0
        scoApp = 0
        bonusStep = bonusReset
        bonus = 9
        moves = 0


    #colisiones con comida

    if head.distance(food) < 20:
        
        
        again = True

        while again == True:                        # para que no caiga la manzana encima del cuerpo o cabeza
            x = random.randrange(-280,280,20)
            y = random.randrange(-280,280,20)
            # x = head.xcor()
            # y = head.ycor()

            if x != head.xcor() or y != head.ycor():
                again = False
            else:
                for newSeg in cue:
                    if newSeg.xcor() != x or newSeg.ycor() != y:
                        again = False



        food.goto(x,y)
        
        newSeg = turtle.Turtle()
        newSeg.speed(0)
        newSeg.shape('square')
        newSeg.color('#AAAAAA')
        newSeg.penup()
        cue.append(newSeg)

        apples +=1
        lastScore = 10 + bonus
        if moves < 10:
            lastScore = lastScore - moves
        else:
            lastScore -= 10

        score = score + lastScore
        scoApp = score // apples
   
        if score > best:
            best = score
        
        updateScore()
        
        bonus = 9
        bonusStep = bonusReset
        moves = 0

    #mover el cuerpo

    totalSeg = len(cue)
    for index in range(totalSeg -1, 0, -1):
        x = cue[index - 1].xcor()
        y = cue[index - 1].ycor()
        cue[index].goto(x,y)
    if totalSeg > 0:
        x = head.xcor()
        y = head.ycor()
        cue[0].goto(x,y)
    
    mov()

    #bonus velocidad

    if head.direction != 'stop':
        bonusStep -= 1
        if bonusStep == 0 and bonus > 0:
            bonus -= 1
            bonusStep = bonusReset
    
    #colisiones con cuerpo

    for newSeg in cue:
        if newSeg.distance(head) < 20:

            for _ in range(7):
                newSeg.color('red')
                wn.update()
                time.sleep(0.1)
                newSeg.color('white')
                wn.update()
                time.sleep(0.1)

            newSeg.color('red')
            wn.update()
            time.sleep(1)
            newSeg.color('#AAAAAA')
            head.goto(0,0)
            head.direction = 'stop'
            
            #mover fuera cola anterior
            for newSeg in cue:
                newSeg.goto(1000,1000)

            cue.clear()
            food.goto(0,100)
            updateScore()
            score = 0
            lastScore = 0
            apples = 0
            scoApp = 0
            bonusStep = bonusReset
            bonus = 9
            moves = 0



    time.sleep(posponer)

#mejoras
# __OK__ puntos en funcion del tiempo/frames Bonus
# __OK__ penalizacion por movimientos
# __OK__ manzanas en posicion en multiplos de 20
# __OK__ definir zona de juego fuera de marcadores demilitada
# __OK__ parpadeo cuando colisiona
# __OK__ añadir intentos en marcadores
# __OK__ añadir tiempo, manzanas y puntuacion/manzana
# __OK__ los intentos se sumen cuando empiezas el movimiento
# __OK__ que los titulos sean fijos y solo se muevan los numeros

# si das muy rapido las teclas la serpiente hace giro 180 grados
# __KO__ manzanas no caigan en cuerpo
