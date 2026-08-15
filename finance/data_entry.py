from datetime import datetime
FORMAT='%d-%m-%Y'
CATEGORYS={'I':'Income', "E":'Expese'}
def get_date(prompt,allow_default=True):
    date_str= input(prompt)

    if allow_default and not date_str:
        return datetime.today().strftime(FORMAT)
    try:
        valid_date=datetime.strptime(date_str,FORMAT)
        return valid_date.strftime(FORMAT)
    except ValueError:
        print(' not a vaild date')
        return get_date(prompt,allow_default)

def get_amount():
    try:
        amt= float(input('enter the amount: '))
        if amt <= 0:
            raise ValueError('amount must be a non-negetive or non-zero val.')
        return amt
    except ValueError as e :
        print(e)
        return get_amount()
    

def get_category():
    category= input('enter the category (I for Income n E for Expense): ').upper()
    if category in CATEGORYS:
        return CATEGORYS[category]
    print('invalid category')
    return get_category()

def get_description():
    return input('enter the description: ')

