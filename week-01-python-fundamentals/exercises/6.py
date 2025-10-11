#Cows and bulls game

import random  
secret =str(random.randrange(1000,9999))

def cowsAndBulls():
    guess = input("Enter a four digit number or \"r\" to reveal the number :  \n")
    bulls = cows  = 0
    if guess.lower() == 'r':
        print("The secret number is", secret)
        return
    else:
        for i in range(0,4):
            if guess[i] == secret[i]:
               bulls+=1
            elif guess[i] in secret:
               cows+=1
    print(f"{bulls} bulls and {cows} cows")
    if bulls == 4:
        print("Congrats, you have guesses the correct number:", secret)
        return
    else: cowsAndBulls()
    

print("Welcome to the Cows and Bulls Game!")
print("Bulls: The number of digits that are correct and in the correct position. \n Cows: The number of digits that are correct but in the wrong position. \n")
cowsAndBulls()
