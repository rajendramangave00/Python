#Creating the function and list
def todo_app():
    todos = []

    #Taking initial tasks
    try:
        for i in range(int(input("How many tasks? "))):
            todos.append(input(f"Enter task {i+1}: "))
    except ValueError:
        print("Enter a valid number.")
        
    #Displying the menu repeatedly
    while True:
        print("\n1.Add  2.Update  3.Delete  4.View  5.Exit")
        
        #Taking the user's choice
        try:
            choice = int(input("Enter choice: "))

            #Add operation
            if choice == 1:
                todos.append(input("Enter task: "))
                print("Task added!")
            
            #update operation
            elif choice == 2:
                old = input("Enter task to update: ")
                if old in todos:
                    todos[todos.index(old)] = input("Enter new task: ")
                    print("Task updated!")
                else:
                    print("Task not found.")

            #delete operation
            elif choice == 3:
                task = input("Enter task to delete: ")
                if task in todos:
                    todos.remove(task)
                    print("Task deleted!")
                else:
                    print("Task not found.")

            #view operation
            elif choice == 4:
                if len(todos) == 0:
                    print("No tasks yet")
                else:
                    number = 1
                    for todo in todos:
                        print(number, ".", todo)
                        number += 1

            #exit operation
            elif choice == 5:
                print("Thank you for using the app!")
                break

            #invalid menu choices
            else:
                print("Choose between 1 and 5.") 

        #if user enter other than integers
        except ValueError:
            print("Enter a valid number.")

#here we called the function
todo_app()
