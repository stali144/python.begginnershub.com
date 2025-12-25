import random
import time


operators=["+","-","*"]
min_operand=3
max_operand=10
total_problems=10

def generate_problem():
    left=random.randint(min_operand,max_operand)
    right=random.randint(min_operand,max_operand)
    operator=random.choice(operators)

    expr=str(left) +" "+operator+ " "+str(right)
    answer=eval(expr)
    return expr,answer
score=0
print("press enter to start!")
print("--------")
start_time=time.time()
for i in range(total_problems) :  

    expr,answer=generate_problem()
    while True:
        guess=input("problem #" + str(i+1) + ":" + expr  +"=")
        if guess==str(answer):
            score +=1
            break
        else:
            break

end_time=time.time()
total_time=start_time-end_time

print("----------")
print(f"you finished in",total_time ,"seconds! and you got" ,score, "correct")
