import random

user_wins=0
computer_wins=0
options=["r","p","s"]

computer=random.rand.choice(options)

while True:
    user_input=input("Type ROCK ,PAPER,SCISSORS or q to quit: ").lower()
    if user_input =="q":
        quit()
   # if user_input not in ["rock","paper","scossors"] :
    if user_input not in options:
       continue
