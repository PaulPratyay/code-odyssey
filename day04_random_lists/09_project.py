import random

game = ["rock", "paper", "scissors"]
human_choice = input("Choose rock, paper or scissors \n").lower()

computer_choice = random.choice(game)

print(f"Computer choose: {computer_choice}")

if human_choice != game[0] and human_choice != game[1] and human_choice != game[2]:
    print("Invalid input. You lose!")
elif human_choice == game[0] and computer_choice == game[2]:
    print("You win!")
elif computer_choice == game[0] and human_choice == game[2]:
    print("You lose!")
elif human_choice > computer_choice:
    print("You win!")
elif computer_choice > human_choice:
    print("You lose!")
else:
    print("Draw")
