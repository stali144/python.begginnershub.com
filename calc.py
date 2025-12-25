import random

def gen_problem():
    num1=input("please enter number: ")
    operator=input("please enter operator: ")
    num2=input("please enter number: ")
    

    if num2==0 and operator== "/":
        print("zero doesnt divide any number")
        exit()
    else:
        exp=str(num1) + operator + str(num2)
        answer=str(eval(exp))
        user=print(str(f"{exp} = {answer}"))

    
gen_problem()
gen_problem()