# Congratulations, you've got a job at Python Pizza! Your first job is to build an automatic pizza order program.
# Based on a user's order, work out their final bill. Use the input() function to get a user's preferences and then add up the total for their order and tell them how much they have to pay.
# Small pizza (S): $15
# Medium pizza (M): $20
# Large pizza (L): $25
# Add pepperoni for small pizza (Y or N): +$2
# Add pepperoni for medium or large pizza (Y or N): +$3
# Add extra cheese for any size pizza (Y or N): +$1

print("Welcome to Python Pizza Deliveries!")
pizza_size = input("Enter the size of your Pizza. S or M or L? ")
pepperoni = input("Would you like to add Pepperoni? Y or N? ")
extra_cheese = input("Would you like to add extra cheese? Y or N? ")

pizza_bill = 0

if pizza_size == "S":
    pizza_bill = 15

    if pepperoni == "Y":
        pizza_bill += 2
    if extra_cheese == "Y":
        pizza_bill += 1

    print(f"Your total bill is: {pizza_bill}")

elif pizza_size == "M":
    pizza_bill = 20

    if pepperoni == "Y":
        pizza_bill += 3
    if extra_cheese == "Y":
        pizza_bill += 1

    print(f"Your total bill is: {pizza_bill}")

else:
    pizza_bill = 25

    if pepperoni == "Y":
        pizza_bill += 3
    if extra_cheese == "Y":
        pizza_bill += 1

    print(f"Your total bill is: {pizza_bill}")
