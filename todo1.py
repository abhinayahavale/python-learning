tasks = []

print("Welcome to the To-Do List App!")


def add_task():
      task = input("Enter task: ")
      tasks.append({"task": task, "status": "Pending"})
      print("Task added successfully!")


def view_tasks():
      if len(tasks) == 0:
          print("No tasks yet.")
      else:
          print("\nYour tasks:")
          for i, task in enumerate(tasks, start=1):
              print(f"{i}. {task['task']} - {task['status']}")


def remove_task():
      if len(tasks) == 0:
          print("No tasks to remove.")
          return

      try:
          number = int(input("Enter task number to remove: "))

          if number < 1 or number > len(tasks):
              print("Invalid task number!")
          else:
              index = number - 1
              tasks.pop(index)
              print("Task removed successfully!")

      except ValueError:
          print("Please enter a valid number!")


def update_status():
      if len(tasks) == 0:
          print("No tasks to update.")
          return

      try:
          number = int(input("Enter task number to update: "))

          if number < 1 or number > len(tasks):
              print("Invalid task number!")
          else:
              index = number - 1
              status = input("Enter new status (pending/completed): ").lower()

              if status in ["pending", "completed"]:
                  tasks[index]["status"] = status.capitalize()
                  print("Status updated successfully!")
              else:
                  print("Invalid status!")

      except ValueError:
          print("Please enter a valid number!")


while True:
      print("\n======= To-Do List Menu =======")
      print("1. Add Task")
      print("2. View Tasks")
      print("3. Remove Task")
      print("4. Update Status")
      print("5. Quit")

      choice = input("Enter your choice: ")

      if choice == "1":
          add_task()
      elif choice == "2":
          view_tasks()
      elif choice == "3":
          remove_task()
      elif choice == "4":
          update_status()
      elif choice == "5":
          print("Thank you for using the To-Do List App!")
          break
      else:
          print("Invalid choice! Please try again.")

