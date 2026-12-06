#Chose random student from the list

import random

print("======Random Student Selection=======")

student=["Ram", "Hari", "Sita", "Samikshya", "Samira", "Rohy"]

number=int(input("How many student do you want to select: "))


if number >= 1 and number <= len(student):
    chose = random.sample(student, number)
    print("Randomly selected students:", chose)

else:
    print("Invalid number! Please enter a number between 1 and 6.")



