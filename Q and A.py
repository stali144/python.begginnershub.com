import random
print("welcome to my computer quiz ")
playing= input("Do you want to play ?").lower()

if playing != "yes":
    quit()

print("okay lets play :")
score=0

answer =input("what does CPU stand for?")

if answer=="central processing unit":
    print("correct")
    score+=1
else :
    print("in correct")

answer2 =input("what does GPU stand for?").lower()

if answer2=="Graphic processing unit ":
    print("correct")
    score+=1

else :
    print("in correct")

answer3 =input("what does RAM stand for?")

if answer3.lower()=="random acces memmory":
    print("correct")
    score+=1

else :
    print("in correct")

print (f"you got {score}")
percentage=(score/4)*100
print(f"you got {percentage}%")