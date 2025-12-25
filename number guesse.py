import random
start=input("hellow there do you want to play ?")

if start.lower()!="yes":
    print("good bye")
    exit()

number=random.randint(1,100)
print({number})

current=0

while True:
    current+=1
    lucky_num=input("enter your lucky number : ")

    if lucky_num.isdigit():
        lucky_num=int(lucky_num)
        if lucky_num<=0:
            print("please type a number greater than zero")
    else:
        print("please input a number next time")
        continue

    if lucky_num==number:
            print("you got it correct")
            break
        
    elif lucky_num < number:
        print("the number you picked is low")
        continue
        
    else:
        print("the number you picked is high ")
        continue

print (f"it took you {current} guesses to get it correct")
print("thank you for playing good bye")