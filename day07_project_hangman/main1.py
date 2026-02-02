import random

from hangman_art import logo, stages
from hindu_gods import gods_list

print(logo)

chosen_god = random.choice(gods_list)
print(chosen_god)
god_len = len(chosen_god)

gem = 6

join = ""

for i in range(god_len):
    join += "_"

print("Guess the name of the God: " + join)

exit_hangman = False
box = []

while not exit_hangman:
    print(f"Total gems: {gem}/6")

    guess_god = input("Guess a letter: ").lower()

    present = ""

    for letter in chosen_god:
        if letter == guess_god:
            present += letter
            box.append(guess_god)
        elif letter in box:
            present += letter
        else:
            present += "_"

    print(present)

    if "_" not in present:
        exit_hangman = True
        print("You have guessed the name of the God. Congratulations 👏🏼")

    if guess_god not in chosen_god:
        gem -= 1
        print(f"{guess_god} is not in the name of the God. You have lost a gem 😟")
        if gem == 0:
            exit_hangman = True
            print(f"The name of the god was {chosen_god}. God bless you 🙏🏼")

    print(stages[gem])
