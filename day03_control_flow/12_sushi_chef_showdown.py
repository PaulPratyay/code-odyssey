print('''                                                
                                88          88  
                                88          ""  
                                88              
,adPPYba, 88       88 ,adPPYba, 88,dPPYba,  88  
I8[    "" 88       88 I8[    "" 88P'    "8a 88  
 `"Y8ba,  88       88  `"Y8ba,  88       88 88  
aa    ]8I "8a,   ,a88 aa    ]8I 88       88 88  
`"YbbdP"'  `"YbbdP'Y8 `"YbbdP"' 88       88 88''')

print("\nWelcome to Iron Chef: Tokyo Night.\nWin with precision")

choice_1 = input('Ingredients run: "Market" or "Pantry"? ').lower()

if choice_1 == "market":

    choice_2 = input('Pick your star: "Salmon" or "Tuna"? ').lower()

    if choice_2 == "tuna":

        choice_3 = input('Technique: "Steam" or "Sear"? ').lower()

        if choice_3 == "sear":

            choice_4 = input('Plating style: "Minimalist", "Tower" or "Sauce"? ').lower()

            if choice_4 == "minimalist":
                print("Elegant Balance - You Win!")
            elif choice_4 == "tower":
                print("Overcomplicated. Game Over.")
            elif choice_4 == "sauce":
                print("Overcomplicated. Game Over.")

        else:
            print("Texture suffers. Game Over.")

    else:
        print("Theme mismatch. Game Over.")

else:
    print("Stale fish-judges frown. Game Over")
