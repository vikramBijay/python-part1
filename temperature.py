# temperature converter 

while True:
    unit = input('enter the unit u want to convert to [ C or F] , e for exit : ').strip().lower()
    print(unit)
    if unit =='e':
        print('------------------------')
        print('exit...')
        print('------------------------')
        break
    if unit not in ['c', 'f']:
        print('invaild temp ')
        continue
    try:
        temp=float(input(f'enter the temp in {'f' if unit=='c' else 'c'}:'))
    except ValueError:
        print('------------------------')
        print('enter the correct valuse')
        print('------------------------')
        continue

    if unit =='c':
        print(f'{temp} F = {round((temp-32)*(5/9),2)}  C')
        
    elif unit == 'f':
         print(f'{temp} C = {round((temp*(9/5))+32,2)} F')
    else :
        print('not vaild')
