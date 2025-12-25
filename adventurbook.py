name=input("type your name")
print(f" welcome  {name} to this adventure")
answer=input("you are a dirt road , " \
"it has come to an end and you can go left or right." \
"which way would you like to go ").lower()

if answer == "left":
    print("you won ")
else:
    print("you lost ")

