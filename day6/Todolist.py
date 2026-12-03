
print("=========== To Do List ===========")

task = []

while True:
    print("\n1. Add a task")
    print("2. View all tasks")
    print("3. Delete a task")
    print("4. Exit the program")

    userchoice = int(input("Enter your choice: "))

    if userchoice == 1:
        note = input("Enter your task: ")
        task.append(note)
        print("Task added successfully!")

    elif userchoice == 2:
        if len(task) == 0:
            print("No tasks available!")

        else:
            print("\nYour Tasks:")
            for i in range(len(task)):
                print(i + 1, ".", task[i])

    elif userchoice == 3:
        if len(task) == 0:
            print("No tasks to delete!")

        else:
            print("\nYour Tasks:")
            for i in range(len(task)):
                print(i + 1, ".", task[i])

            delete = int(input("Enter task number to delete: "))

            if delete >= 1 and delete <= len(task):
                del task[delete - 1]
                print("Task deleted successfully!")

            else:
                print("Invalid task number!")

    elif userchoice == 4:
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice! Please try again.")
