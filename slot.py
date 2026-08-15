# slot machine 
import random
def show_row():
    symbols = ["🍒", "🍋", "🔔", "⭐", "💎", "7️⃣"]
    return [random.choice(symbols) for _ in range(3)]
def print_row(row):
    return ' | '.join(row)
    
def get_pay(row,bet):
    if row[0]==row[1]==row[2]:
        if row[0]=='🍒':
            return bet * 3
        elif row[0]=='🍋':
            return bet * 4
        elif row[0]=='🔔':
            return bet * 5
        elif row[0]=='⭐':
            return bet * 6
        elif row[0]=='💎':
            return bet * 7
        elif row[0]=='7️⃣':
            return bet * 8
    return 0 



balance= 100 
is_run = True
round=0
while is_run:
    if balance>10:
        print('---WELCOME TO SLOT MACHINE---')
        print('----------------------------- \n')
        print('bet $10 for 1 round')
        print('bet $20 for 2 round')
        print('bet $30 for 3 round \n')
        print('-----------------------------')
        
        try:
            bet = int(input('enter the bet:'))
        except ValueError:
            print('invaild value')
        if bet == 10:
            
            round+=1
        elif bet == 20:
            round+=2
        elif bet == 30:
            round+=3
        else:
            print('invaild bet')
            continue
        balance-=bet

        for _ in range(round):

            print(f'number of rounds {round}')

            row=show_row()
            print(print_row(row))
            payout= get_pay(row,bet)
            balance+=payout
            print(f'you won ${payout} current balance ${balance} \n ')
            round -=1
            print(f'round left {round}')

            
        play = input('play again y for yes: ').lower()
        if not play == 'y':
            is_run= False



        