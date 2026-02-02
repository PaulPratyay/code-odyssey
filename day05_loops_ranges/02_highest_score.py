student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]

print("Using Functions: ")
print(max(student_scores))
print(min(student_scores))
print(sum(student_scores))

print("Using for loops (max score): ")
max_score = 0

for score in student_scores:
    if score > max_score:
        max_score = score
print(max_score)

print("Using for loops (min score):")
min_score = student_scores[0]


for score1 in student_scores:
    if score1 < min_score:
        min_score = score1
print(min_score)

print("Using for loops (sum):")

total_score = 0

for s in student_scores:
    total_score = total_score + s
print(total_score)

