class Bank:
    def __init__(self,name,amt):
        self.name= name
        self.amt= amt
    def deposit(self):
        amt= self.amt
        if amt > 0:
            print(f'deposit successful on name of {self.name} of ${amt}')
            return balance+amt
        else:
            print('amount shoud be greater then 0')
            return balance

    def withdraw(self):
        if balance < self.amt:
            print('insufficent balance ')
        if self.amt >= balance:
            print(f'withdraw successful on name of {self.name} of ${self.amt}')
            return balance-self.amt
        else:
            print('amount shoud be greater then 0')
            return balance
    def show_balance(self):
        pass
balance=0
def main():
    print("---banking-----")
    name=input('enter the holder name:')
    try: 
        choice= int(input('enter the choice (1.show balance, 2.withdraw, 3.deposit,4.exit):'))
    except ValueError:
        print('enter the correct value next time')

    if choice == 1:
        print(f'${balance}')
    elif choice==2:
        try:
            amt= int(input('enter the amt: $'))
        except ValueError:
            print('wrong value ')
        p1=Bank(name,amt)
        p1.deposit()

    elif choice==3:
        try:
         amt= int(input('enter the amt: $'))
        except ValueError:
                  print('wrong value ')
        p1=Bank(name,amt)
        p1.deposit()

    else:
        pass
main()