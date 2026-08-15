# weight converter 

while True:
    print('--------------enter the unit u want to convert to-------------------')
    unit=input('enter the unit [kg or lbs] and e for exit : ').strip().lower()
    if unit == 'e':
        print('exiting...')
        break
    if unit not in ['kg','lbs']:
        print('invaild unit')
        continue
    weight=float(input(f'enter your current weight in {'lbs' if unit == 'kg' else 'kg'}: '))

    if unit == 'kg':
        print(f'{weight} lbs = {round(weight/2.205,2)} {unit}')
    elif unit == 'lbs':
        print(f'{weight} kg = {round(weight*2.205,2)} {unit}')
    
