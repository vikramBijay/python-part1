# quiz game

question=("What does CPU stand for?","Which language is most commonly used for AI and Machine Learning?","Which keyword is used to define a function in Python?","Which symbol is used for comments in Python?","Which loop is used when you know how many times you want to repeat?","What does HTML stand for?","Which data type stores True or False?","Which function is used to display output in Python?","Which operator is used for multiplication in Python?","Which of these is a Python list?")

options = (
    ("A. Central Process Unit", "B. Central Processing Unit", "C. Computer Processing Unit", "D. Central Program Utility"),
    ("A. Java", "B. C++", "C. Python", "D. PHP"),
    ("A. function", "B. func", "C. define", "D. def"),
    ("A. //", "B. /* */", "C. #", "D. --"),
    ("A. while", "B. repeat", "C. for", "D. do-while"),
    ("A. Hyper Tool Markup Language", "B. HyperText Markup Language", "C. HighText Machine Language", "D. Home Tool Markup Language"),
    ("A. int", "B. float", "C. string", "D. boolean"),
    ("A. input()", "B. show()", "C. print()", "D. output()"),
    ("A. x", "B. *", "C. %", "D. ^"),
    ("A. (1, 2, 3)", "B. {1, 2, 3}", "C. [1, 2, 3]", "D. <1, 2, 3>")
)

answers = ("B", "C", "D", "C", "C", "B", "D", "C", "B", "C")

guesses=[]
question_num=0
score=0

for Q in question:
    print('-------------------')
    print(Q)
    for option in options[question_num]:
        print(option)
    guess=input('enter the guess (A,B,C,D): ').upper()
    if guess not in ['A','B','C','D']:
        print('in vaild guess')
        continue
    guesses.append(guess)
    if guess == answers[question_num]:
        score +=1
        print('correct')
    else:
        print('incorrect')
        print(f'answer was {answers[question_num]}')
    question_num+=1

print('---------------------------')
print('-----------RESULT-----------')

for ans,guess in zip(answers,guesses):
    print(f'answers: {ans:<15} guesses: {guess}')

scores = score/len(question) * 100

print(f'your total score is {scores}')

print('---------------------------')

