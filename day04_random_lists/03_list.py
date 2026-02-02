states_of_america = ["Delaware", "Pennsylvania", "New Jersey", "Georgia", "Connecticut", "Massachusetts", "Maryland",
                     "South Carolina", "New Hampshire", "Virginia", "New York", "North Carolina", "Rhode Island",
                     "Vermont", "Kentucky", "Tennessee", "Ohio", "Louisiana", "Indiana", "Mississippi", "Illinois",
                     "Alabama", "Maine", "Missouri", "Arkansas", "Michigan", "Florida", "Texas", "Iowa", "Wisconsin",
                     "California", "Minnesota", "Oregon", "Kansas", "West Virginia", "Nevada", "Nebraska", "Colorado",
                     "North Dakota", "South Dakota", "Montana", "Washington", "Idaho", "Wyoming", "Utah", "Oklahoma",
                     "New Mexico", "Arizona", "Alaska", "Hawaii"]

print(states_of_america)
number_of_states = len(states_of_america)
print(number_of_states)
print(states_of_america[0])
print(states_of_america[25])
print(states_of_america[49])
print(states_of_america[number_of_states - 1])

print(states_of_america[-1])
print(states_of_america[-25])
print(states_of_america[-50])

fruits = ["Mangoo", "PPineapple", "Pappaya"]

print(fruits)

fruits[0] = "Mango"
fruits[1] = "Pineapple"
fruits[2] = "Papaya"

print(fruits)

fruits.append("Lychee")

print(fruits)

fruits.append("Jackfruit")
print(fruits)

fruits.extend(["Guava", "Pomegranate"])

print(fruits)
