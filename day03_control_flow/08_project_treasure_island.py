print('''*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************''')

print("Welcome to the Treasure Island!\nYour mission is to find the treasure 💎")

choice_1 = input('You\'re at the crossroad. Which direction would you like to go? "Left" or "Right" ').lower()

if choice_1 == "left":

    choice_2 = input('You\'re at the bank of a lake. Would you like to "Swim" or "Wait" ').lower()

    if choice_2 == "wait":

        choice_3 = input('Which color door would like to open? "Red", "Yellow" or "Blue"? ').lower()

        if choice_3 == "red":
            print("You entered a room full of fire 🔥 Game Over.")
        elif choice_3 == "yellow":
            print("You have found the treasure. The 💎 is yours.")
        elif choice_3 == "blue":
            print("You entered a room with a tiger inside 🐯 You got eaten.")
        else:
            print("No such doors. Sorry, you have missed the treasure.")
    else:
        print("You were attacked by crocodiles while swimming. Game Over.")

else:
    print("You have fallen into a hole 🕳️ Game Over.")
