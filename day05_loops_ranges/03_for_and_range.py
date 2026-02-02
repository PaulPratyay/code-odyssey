# range(start, stop, step) generates numbers:
# - start: first number (included)
# - stop:  last limit (EXCLUDED)
# - step:  how much to increment by (default = 1)

# This prints the range object itself, not the numbers.
print(range(1, 10))

# counts 1 up to 9; 10 is NOT included
print("\nPrinting 1 through 9 (stop is exclusive): ")
for i in range(1, 10):
    print(i)

# counts 1....10
print("\nPrinting 1 through 10 (include 10 by using stop = 11): ")
for o in range(1, 11):
    print(o)

# Print odd numbers between 1 and 10
print("\nPrinting 1 through 10 with a step of 2 (odd numbers): ")

for p in range(1, 11, 2):
    print(p)

# Print even numbers between 1 and 10
print("\nPrinting 1 through 10 with a step of 2 (even numbers): ")

for n in range(2, 11, 2):
    print(n)

# count down from 10 to 1 (negative step):
print("\nPrinting 10 to 1")
for k in range(10, 0, -1):
    print(k)

# Start at 0 by default:
print("\nPrinting with 0")
for r in range(10):
    print(r)
