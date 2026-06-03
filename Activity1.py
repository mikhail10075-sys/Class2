import random
playing = True

x = random.randint(1,10)
number = str(x)

print("Welcome to number guessing game, the computer will choose a random value from 0 to 9 for you to guess.")
print("Good Luck!")

while playing == True:
    guess = input("Guess a number: ")
    if number == guess:
        print("Hooray! your guess is correct.")
        playing = False
    elif guess > number:
        print("Too High, try again")
        
    elif guess < number: 
        print("Too Low, try again")  


    