import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_images = [rock, paper, scissors]

human = int(input("Choose 0 for Rock, 1 for Paper and 2 for Scissors \n"))

if 0 <= human <= 2:
    print(game_images[human])

computer = random.randint(0, 2)
print(f"Computer choose: {computer}")
print(game_images[computer])

if human > 2 or human < 0:
    print("Invalid input. You lose!")
elif human == 0 and computer == 1:
    print("You lose!")
elif human == 0 and computer == 2:
    print("You win!")
elif human == 1 and computer == 0:
    print("You win!")
elif human == 1 and computer == 2:
    print("You lose!")
elif human == 2 and computer == 0:
    print("You lose!")
elif human == 2 and computer == 1:
    print("You win!")
else:
    print("Draw!")
