import random
possible_choices = ["rock","paper","scissors"]

print("Let's play Rock, Paper, Scissor! (Type 'end' to break the program)")

while True:
    computer_choice = random.choice(possible_choices)
    user_input = input("Choose: ")

    if user_input == computer_choice:
        print("It is a tie!")
        print("The computer chose - ",computer_choice)
    elif user_input == "rock" and computer_choice == "paper":
        print("Computer wins!")
        print("The computer chose - ",computer_choice)
    elif user_input == "scissor" and computer_choice == "rock":
        print("Computer wins!")
        print("The computer chose - ",computer_choice)
    elif user_input == "paper" and computer_choice == "scissor":
        print("Computer wins")
        print("The computer chose - ",computer_choice)
    elif user_input == "end":
        break
    else:
        print("User wins!")
        print("The computer chose - ",computer_choice)