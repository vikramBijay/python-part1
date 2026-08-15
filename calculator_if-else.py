# if else
while True:
    choice = input('enter the choice E for exit , +,-,*,/:')
    if choice.upper() == 'E':
        print('system off...')
        break
    if choice not in ['+', '/', '*','-']:
        print('invaild chlice')
        continue
    a=float(input('enter the 1st num : '))
    b=float(input('enter the 1st num : '))

    if choice == '+':
        print(round(a+b,2))
    elif choice == '-':
        print(round(a-b,2))
    elif choice == '*':
        print(round(a*b,2))
    elif choice == '/':
        if b== 0:
            print('cant divide by zero')
        else:
            print(round(a/b,2))
    

print('calculate again...')
