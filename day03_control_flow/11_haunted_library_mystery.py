print("Midnight at Wren Library.\nUnravel the whispering shelves.")

choice_1 = input('Where do you start? "Archives" or "Attic"? ').lower()

if choice_1 == "archives":

    choice_2 = input('Pick a light: "Lantern" or "Flash"? ').lower()

    if choice_2 == "lantern":

        choice_3 = input('On a note: solve "Cipher" or use brute "Force"? ').lower()

        if choice_3 == "cipher":

            choice_4 = input('Three doors: "Oak", "Iron", or "Mirror"? ').lower()

            if choice_4 == "oak":
                print("Wrong door, spirits awaken. Game Over.")
            elif choice_4 == "mirror":
                print("You open a passage behind reflections. Mystery solved!")
            elif choice_4 == "iron":
                print("Wrong door, spirits awaken. Game Over.")
        else:
            print("Alarmed locks shut. Game Over.")
    else:
        print("Glare hides invisible ink. Game Over.")

else:
    print("Dust collapses the staircase. Game Over.")
