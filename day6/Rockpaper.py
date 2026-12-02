import random
print("======== Rock Paper Scissors ========")

choices = ["rock", "paper", "scissors"]

userchoice = input("Enter rock, paper, or scissors: ").lower()
computerchoice = random.choice(choices)

print("Computer chose:", computerchoice)

if userchoice == computerchoice:
    print("It's a Draw!")

elif userchoice == "rock" and computerchoice == "scissors":
    print("Congratulations! You win!")

elif userchoice == "paper" and computerchoice == "rock":
    print("Congratulations! You win!")

elif userchoice == "scissors" and computerchoice == "paper":
    print("Congratulations! You win!")

elif userchoice in choices:
        print("You lose!")

else:
        print("Invalid choice! Please enter rock, paper, or scissors.")


