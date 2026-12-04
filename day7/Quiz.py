print("=========Python Quiz============")
print("Welcome! Test your Python Knowledge")


#questions in dictionery
def qst():
 score=0
 questions = [
    {
        "question": "1. Which function is used to display output in Python?",
        "options": ("print()", "input()", "type()", "len()"),
        "answer": 1
    },
    {
        "question": "2. Which symbol is used for comments in Python?",
        "options": ("//", "#", "/*", "&"),
        "answer": 2
    },
    {
        "question": "3. What is the data type of 10?",
        "options": ("float", "string", "integer", "boolean"),
        "answer": 3
    },
    {
        "question": "4. Which keyword is used to define a function?",
        "options": ("function", "define", "def", "fun"),
        "answer": 3
    },
    {
        "question": "5. Which data structure stores key-value pairs?",
        "options": ("List", "Tuple", "Dictionary", "Set"),
        "answer": 3
    }
]
 for question in questions:
    print()
    print(question["question"])
    print("1.", question["options"][0])
    print("2.", question["options"][1])
    print("3.", question["options"][2])
    print("4.", question["options"][3])
    
    #check user answer
    while True:
     try:
      useranswer = int(input("Choose your answer (1-4): "))

      if useranswer >=1 and useranswer<=4:
         break
      else:
         print("Please enter number between 1 and 4: ")
     except ValueError:
      print("Invalid input! Please enter a number.")

    if useranswer == question["answer"]:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")
        print("Correct answer:", question["options"][question["answer"] - 1])
    
 print("Quiz completed!")
 print("Your final score:", score, "/", len(questions))



while True: 
 answer=input("Are you ready (Yes/No): ").strip().lower()
#Handle user input
 if answer == "yes":
        print("Let's start the quiz!")
        qst()
        break

 elif answer == "no":
        print("Okay! Come back when you are ready.")
        break
       
 else:
        print("Invalid input! Please enter Yes or No.")



