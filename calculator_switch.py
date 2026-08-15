# switch statement 

while True:
    choice=input('enter the choice , [+,-,/,*,E for exit]: ')
    if choice.upper() == 'E':
        print('system off..')
        break
    if choice not in ['+', '-', '/','*']:
        print('invaild choice')
        continue

    a= float(input('enter the 1st num:'))
    b=float(input('enter the 2nd num:'))

    match(choice):
        case '+':
            print(round(a+b,2))
        case '*':
            print(round(a*b,2))
        case '-':
            print(round(a-b,2))
        case '/':
            if b==0:
               print('cant divide by zero ')
            else:
               print(round(a/b,2))
        case _:
            print('invaild choice')