def calculate_love_score(name1, name2):
    i = 0
    list1 = ["t", "r", "u", "e"]
    list2 = ["l", "o", "v", "e"]
    for letter in list1:
        if letter in name1:
            i += 1
        if letter in name2:
            i += 1

    true_score = i

    i = 0

    for letter1 in list2:
        if letter1 in name1:
            i += 1
        if letter1 in name2:
            i += 1

    love_score = i
    concatenate = str(true_score) + str(love_score)

    print(concatenate)

calculate_love_score("angela yu", "jack bauer")


