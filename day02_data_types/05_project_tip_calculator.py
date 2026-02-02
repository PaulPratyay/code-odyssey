print("Welcome to the tip calculator!")

total_bill = float(input("What is your total bill?" + "$"))
total_guests = int(input("How many of you enjoyed the meal together?"))
tips_in_percentage = int(input("How much would you like to add for tip? 10, 12, 15?"))

print(f"Your share of the total bill is: {round(total_bill/total_guests * (tips_in_percentage/100 + 1), 2)}")
