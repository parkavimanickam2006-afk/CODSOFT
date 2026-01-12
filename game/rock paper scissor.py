import random
print("Welcome to Rock Paper Scissor Game!!")
user_choice = int(input("Type 0 for Rock 1 for Paper and 2 for Scissor "))

if user_choice > 2:
    print("You Entered invalid number, You Lose")
else:
    computer_choice = random.randint(0,2)
    print(computer_choice)
    if user_choice == computer_choice:
        print("It's a tie!!")
    elif user_choice == 0 and computer_choice == 2:
        print("You Win!!")
    elif user_choice == 2 and computer_choice == 0:
        print("You Lose!!")
    elif user_choice > computer_choice:
        print("You Win!!")
    elif user_choice < computer_choice:
        print("You Lose!!")
