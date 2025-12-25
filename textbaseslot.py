import random
MAX_LINES=3
MAX_BET=100
MIN_BET=1

ROWS=3
COL=3

symbol_count={
    "A":2,
    "B":4,
    "C":6,
    "D":8,
}


def deposit():
    while True:
        amount=input("How much would you like to deposit ?")   
        if amount.isdigit():
            amount=int(amount)
            if amount >0:
                break
            else:
                print("amount must be greater than 0.")
        else:
            print("please enter a number")
    return amount 
deposit()

def get_number_of_line():
    while True:
        line=input("enter the number of lines to bet on (1-"+str(MAX_LINES) +" )? ")
        if line.isdigit():
            lines=int(line)
            if 1<=lines<=MAX_LINES:
                break
            else:
                print("enter a valid number of lines")
        else:
            print("please enter a number")
    return lines


def get_bet():
   while True:
    amount=input("what would you like to bet on each line?$")
    if amount.isdigit():
        amount=int(amount)
        if MIN_BET <= amount <= MAX_BET :
            break
            
        else:
                print("amount must be between ${MIN_BET} - ${MAX_BET}.")
    else:
            print("please enter a number")
    return get_bet


def main():
  balance=deposit()
  lines=get_number_of_line()
  while True:
    bet=get_bet()
    total_bet= bet*lines
    if total_bet>balance:
        print(f"you do not have enough to bet that amount,your carrent balance is ${balance}")
    else:
        break
    print(f"you are betting ${bet} on {lines} line. Total bet is equal to:${total_bet}")

    print(balance,lines)



main()