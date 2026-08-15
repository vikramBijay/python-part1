

def show_balance():
    print(f"your current balance is ${balance}")
def withdraw():
    try:
             amt=int(input('enter the about to withdraw:'))
    except ValueError:
             print('invaild')
             return balance
    if amt>balance:
        print( 'insufficent balance')
        return balance
    elif amt <= 0 :
        print('amouhnt bcoz be in negitive or zero')
        return balance
    else:
         print(f'${amt} withdraw')
         return balance-amt
        
def deposit():
    try:
         amt=int(input('enter the about to deposit:'))
    except ValueError:
         print('invaild')
         return balance
    
    if amt <= 0 :
            print('amouhnt bcoz be in negitive or zero')
            return balance
    else:
             print(f'${amt} deposit')
             return balance+amt

balance=0
is_running = True

while is_running:
    print('----banking-----')
    option =int(input("1.show balance , 2.withdraw , 3.deposit , 4.exit (enter 1,2,3,4):" ))
    if option not in [1,2,3,4]:
        print('invaild')
        continue
    match option:
        case 1:
            show_balance()
        case 2:
            balance=withdraw()
        case 3:
            balance=deposit()
        case 4:
            print('exiting')
            is_running=False
        case _ :
            print('invaild choices')
