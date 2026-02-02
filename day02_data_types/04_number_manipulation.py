bmi = 84 / 1.65 ** 2
print(bmi)

# Rounding a number

print("Rounding a number")

print(int(bmi))

print(round(bmi))

print(round(bmi, 3))

print(round(2.5))
print(round(2.8))

# Assignment Operator

print("Assignment Operators")
score = 10

#   +=

score += 15
print(score)

#   -=

score -= 10
print(score)

#   *=

score *= 2
print(score)

#   /=

score /= 15
print(score)

# f-strings

print("f-strings")

aws_score = 807
total_score = 1000
certification_complete = True

print(f"You AWS Certified AI Practitioner score is {aws_score} out of {total_score} and your certification completion is {certification_complete}")
