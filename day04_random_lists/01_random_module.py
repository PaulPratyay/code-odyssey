import random
import my_module

# Print Random Numbers From 1 to 10

print("Print random numbers from 1 to 20")

random_integers = random.randint(1, 20)
print(random_integers)

# Calling my_module class and printing my_fav_integer

print("\nPrint my fav number from \'my_module\' class")
print(my_module.my_fav_integer)

# Random floating point numbers from 0 to 1

print("\nRandom floating numbers from 0 to 1")

random_float_0_to_1 = random.random()
print(random_float_0_to_1)

# Print floating point numbers from 0 to 12

print("\nPrint floating point numbers from 0 to 12")

random_float_numbers_from_0_to_12 = random.random() * 12
print(random_float_numbers_from_0_to_12)

# Random Floating Point Numbers from 1 to 20

print("\nPrint floating point numbers from 1 to 20 ")

random_float = random.uniform(1, 20)
print(random_float)
