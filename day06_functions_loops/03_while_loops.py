# 1) Program to count from 1 to 10

print("Program to count from 1 to 10")
a = 1

while a <= 10:
    print(a)
    a += 1

# # Program to Count down from 5 to 1

print("Program to Count down from 5 to 1")

b = 5

while b >= 1:
    print(b)
    b -= 1

# Ask for a password until it's correct

print("Ask for a password until it's correct")

secret_password = "python108"

user_input = input("Enter your secret password: ")

while user_input != secret_password:
    print("Access Denied!")
    user_input = input("Please enter you secret password correctly: ")

print("Access Granted!")

# Add numbers until user enters 0

print("Add numbers until user enters 0")

c = 0

user_input1 = int(input("Enter your number: "))

while user_input1 != 0:
    c += user_input1
    user_input1 = int(input("Enter your number: "))

print(f"The summation of all the numbers you entered: {c}")

# Guess the secret number

print("Program to guess the secret number: ")

secret_number = 108

user_input2 = int(input("Guess the secret number: "))

while user_input2 != secret_number:
    if user_input2 < secret_number:
        print("Too low")
    else:
        print("Too high")

    user_input2 = int(input("Guess the secret number again: "))

print("You got it!")

# Only even numbers from 2 to 20

print("Program to print only even numbers from 2 to 20")

d = 2

while d <= 20:
    print(d)
    d += 2

print("Program to print only odd numbers from 1 to 20")

e = 1

while e <= 20:
    if e % 2 != 0:
        print(e)
    e += 1

# Make a menu that keeps showing options until the user chooses to quit

print("Program to make a menu that keeps showing options until the user chooses to quit")

user_input3 = " "

while user_input3 != 3:
    print("1. Say Hello")
    print("2. Say Goodbye")
    print("3. Quit")

    user_input3 = int(input("Chose an option: "))

    if user_input3 == 1:
        print("Hello")
    elif user_input3 == 2:
        print("Goodbye")
    elif user_input3 == 3:
        print("Exiting")
    else:
        print("Invalid Option")

# Count the digits in a number

print("Program to count digits in a number: ")

count = 0
number = int(input("Enter a digit: "))

n = number

while n > 0:
    n = n // 10
    count += 1

print(f"The digit has {count} numbers.")

# number = int(input("Enter your digits: "))
#
# count = 0
# n = number
#
# while n > 0:
#     n = n // 10
#     count += 1
#
# print(f"This number has {count} digits.")
