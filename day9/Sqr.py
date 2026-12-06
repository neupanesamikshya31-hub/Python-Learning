# Write a program that: Imports the math module, Asks the user to enter a number., Displays its square root,  Displays its ceiling and 
# floor values,Displays its factorial (only for non-negative integers).

import math

user=int(input("Enter a number: "))

if user < 0:
        print("Negative numbers are not allowed for square root and factorial.")

else:
    square=math.sqrt(user) 
    print("Square: ", square)
    
    ceiling=math.ceil(user)
    print("Ceiling: ",ceiling)

    floor=math.floor(user)
    print("Floor: ", floor)

    factorial=math.factorial(user)
    print("Factorial: ", factorial) 