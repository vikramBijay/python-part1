class Std:
    def __init__(self,name,age,marks):
        self.name= name
        self.age = age
        self.marks= marks

    def display(self):
        print(f'name:{self.name} age:{self.age}')

    def is_passed(self):
        if self.marks >= 40 :
            print('pass')
        else:
            print('fail')
    def get_grade(self):
        grade=self.marks
        if grade>=90 :
            print('A')
        elif grade >=75 :
            print('B')
        elif grade >=55 :
            print('c')
        elif grade >=40 :
            print('B')

s1= Std('bijay',21,40)
s2= Std('vik',22,90)

s1.display()
s1.is_passed()
s1.get_grade()
s2.display()
s2.is_passed()
s2.get_grade()



