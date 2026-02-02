print(len("12345"))
print(len("Python"))

# Checking Data Type

print(type("Python"))
print((type(1902)))
print(type(3.141559))
print((type(True)))

# Type Conversion

print(int("123") + int("345"))  # Converting String data type to integer data type
print(str(123) + str(456))  # Converting integer data type to string data type

print(float("53.75") + float("65.38"))  # Converting String data type to float data type
print(str(34.12) + str(16.43))  # Converting float data type to string data type

print(int(12.54) + int(65.34))  # Converting float data type to int data type
print(float(12) + float(56))  # Converting int data type to float

print(bool("true"))  # Converting String data type to boolean data type


print("Number of letters in your name: " + str(len(input("Enter your name: "))))
