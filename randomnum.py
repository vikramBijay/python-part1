import random

low = 0 
high=100

while True:
    rannum = random.randint(low , high)
    guesses= 0

    # inner loop 
    while True:
        guess= int(input(f'enter the guess in b/w {low} and {high}: '))
        if guess < low or guess > high:
            print("invaild guess")
            continue
        guesses +=1
        if guess > rannum:
            print('too high')
        elif guess < rannum:
            print('too low')
        elif guess == rannum:
            print(f'correct guess! answer was {rannum}')
            print(f'number of guesses took {guesses}')
            break
    play=input('play again ? y oe n ').lower()
    if play != 'y':
        print('exit..')
        break
