def todo_app():
    print("     TODO APP")

    tasks = []

    while True:
        print("\n1. Add task")
        print("2. View task")
        print("3. Mark as done task")
        print("4. Remove task")
        print("5. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            # Add tasks
            if choice == 1:
                title = input("Enter your task: ").strip()
                if title == "":
                    print("Task cannot be empty!")
                else:
                    tasks.append([title, False])  # [task name, done?]
                    print("Task added!")

            # view tasks
            elif choice == 2:
                if len(tasks) == 0:
                    print("No tasks found.")
                else:
                    print("\n--- Your Tasks ---")
                    number = 1
                    for task in tasks:
                        if task[1]:
                            status = "Done"
                        else:
                            status = "Pending"
                        print(number, ".", task[0], "[" + status + "]")
                        number = number + 1

            # Mark as done
            elif choice == 3:
                if len(tasks) == 0:
                    print("No tasks found.")
                else:
                    try:
                        number = int(input("Enter task number to mark as done: "))
                        if number >= 1 and number <= len(tasks):
                            tasks[number - 1][1] = True
                            print("Task marked as done.")
                        else:
                            print("Invalid task number!")
                    except ValueError:
                        print("Please enter a number!")
            
            # remove tasks
            elif choice == 4:
                if len(tasks) == 0:
                    print("No tasks found.")
                else:
                    try:
                        number = int(input("Enter task number to delete: "))
                        if number >= 1 and number <= len(tasks):
                            removed = tasks.pop(number - 1)
                            print("Deleted:", removed[0])
                        else:
                            print("Invalid task number!")
                    except ValueError:
                        print("Please enter a number!")

            # exit from application
            elif choice == 5:
                print("\nThank You For Using TODO App!")
                print("Have a great day")
                break

            else:
                print("Invalid choice! Please enter 1 to 5.")
        except ValueError:
            print("Enter a valid number.")
            
todo_app()
