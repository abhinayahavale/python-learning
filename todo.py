tasks = []
print("welcome to the To-Do-Task")
def add_task(task):
    tasks.append(task)
    print("Task added sucessfully!")
def view_task():
    if len(tasks) == 0:
        print("no tasks yet")
    else:
        print("\n your Tasks:")
        for i, task in enumerate (tasks,start=1):
            print(f"{i}.{task}")

while True:
    print("\n------ To-Do Menu -------")
    print("1. Add task")
    print("2. View Tasks")
    print("3. Quit")

    choice = input("enter your choice: ")

    if choice == "1":
        task = input("Enter your task: ")
        add_task(task)

    elif choice == "2":
        view_task()

    elif choice == "3":
        print("Thank you for using the To-Do List App!")
        break
    else:
        print("Invaild choice! please try again.")

