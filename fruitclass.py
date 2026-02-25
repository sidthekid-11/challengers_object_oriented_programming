import random

class fq:
    def __init__(self):
        
        self.fruits = {'apple' : 'red',
                       'banana' : 'yellow',
                       'watermelon' : 'green',
                       'orange' : 'orange',
                       'blueberry' : 'blue'}

    def quiz(self):
        while (True):
            fruit, color = random.choice(list(self.fruits.items()))
            print("What is the color of {}".format(fruit))
            user = input()

            if(user.lower() == color):
                print("Correct answer")
            else:
                print("Wrong answer")

            option = int(input("Please enter 0 if you want to make one more flashcard or else enter 1: "))
            if (option):
                break

print("welcome to fruit quiz!")
fruit = fq()
fruit.quiz()
            
    
    
    



        
