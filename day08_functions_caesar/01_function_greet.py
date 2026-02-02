def greet():
    print("Different ways of greeting: ")
    print("1. Hello")
    print("2. Namaskar")
    print("3. Jai Shri Krishna")
    print("4. Vanakkam")
    print("5. Ram Ram")
    print("6. Pranam")
    print("7. Jai Jinendra")
    print("8. Khamma Ghani")


greet()


# Functions that allows for inputs

def greet_with_name(name):
    print(f"Hello {name}!")
    print(f"How are you doing, {name}?")
    print(f"How is the weather today, {name}?")

greet_with_name("Paul")

# In the above program, name is the 'parameter' and Paul is the 'argument'


# Life in weeks

def life_in_weeks(age):
    x = (80-age) * 53
    print(f"You have {x} weeks left.")

life_in_weeks(30)

# Functions with more than 1 input

def greet_with_name_location(names, location):
    print("Hello " + names + "," "are you living in " + location + "?")

greet_with_name_location("Paul", "Pennsylvania")
greet_with_name_location(location="Delaware", names="Praty")