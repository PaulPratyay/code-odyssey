print("Welcome to treasure Island.\nYour mission is to find the treasure")

choice_1 = input('Want to go "Left" or "Right"? ')

if choice_1 == "Right" or choice_1 == "right":
    print("Fall into a hole. Game Over.")
else:
    choice_2 = input('Want to "Swim" or "Wait"? ')

    if choice_2 == "Swim" or choice_2 == "swim":
        print("Attacked by trout. Game Over.")
    else:
        choice_3 = input('Which door? "Red", "Blue" or "Yellow"')

        if choice_3 == "Red" or choice_3 == "red":
            print("Burned by fire. Game over.")
        elif choice_3 == "Yellow" or choice_3 == "yellow":
            print("You won!")
        elif choice_3 == "Blue" or choice_2 == "blue":
            print("Eaten by beasts. Game Over.")
        else:
            print("Game Over")



