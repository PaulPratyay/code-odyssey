print("Welcome to the Rollercoaster Ride!")

height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can take the ride")

    age = int(input("What is your age? "))

    if age <= 12:
        bill = 5
        print("Pay $5")
    elif age <= 18:
        bill = 7
        print("Pay $7")
    else:
        bill = 12
        print("Pay $12")

    wants_photo = input("Do you want to have a photo take? Type 'y' for Yes and 'n' for No")

    if wants_photo == "y":
        bill += 3

        print(f"Your total bill for the ride is ${bill}")
    else:
        print(f"Your total bill for the ride is ${bill}")
else:
    print("Sorry! You have to grow taller to take the ride.")
