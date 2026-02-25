class flash:
    def __init__(self,word,meaning):
        self.word = word
        self.meaning = meaning
    def __str__(self):
        return self.word + '('+self.meaning+')'
    
cards = []

while(True):
    word = (input("Enter your word for the flashcard: "))
    meaning = (input("Enter your meaning for the flashcard: "))

    cards.append(flash(word,meaning))
    opt = int(input("Please enter 0 if you want to make one more flashcard or else enter 1: "))

    if opt: 
        break
for i in(cards):
    print(i)