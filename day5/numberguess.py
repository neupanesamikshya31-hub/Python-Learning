import random

#random number
randomnumber=random.randint(1,10)

print("=========Random Number Guessing Game")
print("I will guess number between 1 to 10")

attempt=0

#ask user
usernumber=int(input("Guess a number: "))

while usernumber != randomnumber:

     if usernumber < randomnumber:
        print("Go Higher")

     elif usernumber > randomnumber:
        print("Go Lower")

     usernumber = int(input("Try again: "))
     attempt += 1
print("Congratulations! You guess right number")
print("Total attempt: ", attempt)