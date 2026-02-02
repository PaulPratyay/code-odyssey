print(
    "Hare Krishna Hare Krishna, Krishna Krishna Hare Hare, Hare Rama Hare Rama, Rama Rama Hare Hare || Om Nama Bhagabatey Bashudevaya || Om Ganeshaya Nama")

import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v',
           'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R',
           'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

user_input_letters = int(input("How many letters do you want in your password? "))
user_input_numbers = int(input("How many numbers do you want in your password? "))
user_input_symbols = int(input("How many symbols do you want in your password? "))

pwd_list = []

for abc in range(0, user_input_letters):
    pwd_list.append(random.choice(letters))

for abc in range(0, user_input_numbers):
    pwd_list.append(random.choice(numbers))

for abc in range(0, user_input_symbols):
    pwd_list.append(random.choice(symbols))

print(pwd_list)
random.shuffle(pwd_list)
print(pwd_list)

pwd = ""

for test in pwd_list:
    pwd = pwd + test

print(f"Your generated password is: {pwd}")

