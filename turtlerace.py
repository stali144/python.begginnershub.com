import turtle
import time
import random
WIDTH,HEIGHT=500,500
COLORS=["red","green","blue","orange","yellow","black","purple","pink","cyan","brown"]

def get_number_racers():
    racers=0
    while True:
        racers=input("enter the number of racers (2-10)?")
        if racers.isdigit():
            racers=int(racers)
        else:
            print("Input is not numeric ... Try Again!")
            continue

        if 2<=racers<=10 :
            return racers
        else:
            print("numbers not in range 2-10. Try again")

def race(colors):
    turtles=create_turtles(colors)

    while True:
        for racer in turtles:
            distance= random.randrange(1,20)
            racer.forward(distance)
            x,y=racer.pos()
            if y>=HEIGHT//2 -10:
                return colors[turtles.index(racer)]

def create_turtles(colors):
    turtles=[]
    spacingx=WIDTH//(len(colors)+1)
    for i, color in enumerate(colors):
        racer=turtle.Turtle()
        racer.color(color)
        racer.shape("turtle")
        racer.left(90)
        racer.penup()
        racer.setpos(-WIDTH//2 + (i+1)*spacingx,-HEIGHT//2 +20)
        racer.pendown()
        turtles.append(racer)  
    return turtles
        

def turtle_set_up():
    screen=turtle.Screen()
    screen.setup(WIDTH,HEIGHT)
    screen.title("Turtle Racing ")


racers=get_number_racers()
turtle_set_up()


random.shuffle(COLORS)
colors=COLORS[:racers]

winner=race(colors)
print(f"winner is turtle with {winner}")
time.sleep(5)
