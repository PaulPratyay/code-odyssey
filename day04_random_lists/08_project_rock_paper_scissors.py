import random

human_choice = input("Choose Rock, Paper, or Scissors \n").lower()

rps = ["rock", "paper", "scissors"]

computer_choice = random.choice(rps)

print(f"Computer Choose: {computer_choice}")

if human_choice == rps[0] and computer_choice == rps[1]:
    print("You lose!")
elif human_choice == rps[0] and computer_choice == rps[2]:
    print("You Win!")
elif human_choice == rps[1] and computer_choice == rps[0]:
    print("You Win!")
elif human_choice == rps[1] and computer_choice == rps[2]:
    print("You lose!")
elif human_choice == rps[2] and computer_choice == rps[0]:
    print("You lose!")
elif human_choice == rps[2] and computer_choice == rps[1]:
    print("You win!")
else:
    print("Draw")