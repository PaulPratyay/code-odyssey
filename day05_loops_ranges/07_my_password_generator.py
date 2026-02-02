import random

print(
    '"Hare Krishna Hare Krishna Krishna Krishna Hare Hare, \n Hare Rama Hare Rama Rama Rama Hare Hare" \n "Om Nama Bhagabatey Bashudevaya" \n "Om Ganeshaya Nama"')

letters = ['O', 'E', 'S', 'H', 'M', 'I', 'T', 'A', 'B', 'I', 'W', 'P', 'R', 'Y', 'U', 'L', 'o', 'e', 's', 'h', 'm', 'i',
           't', 'a', 'b', 'i', 'w' 'p', 'r', 'y', 'u', 'l']
numbers = ['0', '2', '1', '8', '9']
symbols = ['*', '#', '@', '!', '$']

u_i_letters = int(input("How many letters would you like to have in your password? "))
u_i_numbers = int(input("How many numbers would you like to have in your password? "))
u_i_symbols = int(input("How many symbols would you like to have in your password? "))

password_list = []

for alphabet in range(0, u_i_letters):
    password_list.append(random.choice(letters))

for num in range(0, u_i_numbers):
    password_list.append(random.choice(numbers))

for sym in range(0, u_i_symbols):
    password_list.append(random.choice(symbols))

print(password_list)
random.shuffle(password_list)
print(password_list)

password = ""

for char in password_list:
    password += char

print(f"Your generated password: {password}")
