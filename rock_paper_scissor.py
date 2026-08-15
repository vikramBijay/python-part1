import random 


option = ('rock', 'paper', 'scissor')
is_run = True

while is_run:
    print('-------best in 3 game')
    pscore=0
    cscore=0
    for round in range(3):
        
        computer=random.choice(option)
        player=input('enter the choice [ROCK , PAPER , SCISSOR]: ').lower()

        if player not in ['rock', 'paper', 'scissor']:
            print('invaild chocie')
            continue
        
        if player == 'rock' and computer=='scissor':
            pscore+=1
            print(f'player win, computer choice was {computer} player score: {pscore} and comp score: {cscore}')
        elif player == 'scissor' and computer=='paper':
            pscore+=1
            print(f'player win, computer choice was {computer} player score: {pscore} and comp score: {cscore}')
        elif player == 'paper' and computer=='rock':
            pscore+=1
            print(f'player win, computer choice was {computer} player score: {pscore} and comp score: {cscore}')
        elif player == computer:
            print('its a tie')
        else:
             cscore+=1
             print(f'computer win,computer choice was {computer} player score: {pscore} and comp score: {cscore}')

        if pscore==2 or cscore==2:
            break

    if pscore > cscore:
        print(f'player win the match {pscore} , computer: {cscore}')
        
    elif cscore>pscore:
        print(f'computer win the match {cscore} , player {pscore}')
    else: 
        print('draw')
    play = input('want to play again y or n ').lower()
    if play not in ['y','n']:
        print('invaild')
        continue
    if not play == 'y':
        break

            

            
