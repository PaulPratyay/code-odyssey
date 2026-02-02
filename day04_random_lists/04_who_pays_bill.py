import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

# Goal is to print random names from the list

# Solution 1

print(random.choice(friends))

# Solution 2

random_index = random.randint(0, 4)
print(friends[random_index])

# Solution 3

random_index_number = random.randint(0, 4)

if random_index_number == 0:
    print(friends[0])
elif random_index_number == 1:
    print(friends[1])
elif random_index_number == 2:
    print(friends[2])
elif random_index_number == 3:
    print(friends[3])
else:
    print(friends[4])
