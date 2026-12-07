#Creating the function and list
def todo_app():
    todos = []

    #Taking initial tasks
    try:
        for i in range(int(input("How many tasks? "))):
            title = input(f"Enter task {i+1}: ")
            todos.append([title,False])
    except ValueError:
        print("Enter a valid number.")
        
    #Displying the menu repeatedly
    while True:
        print("\n1.Add 3.Delete  4.View 5.Mark 6.Exit")
        
        #Taking the user's choice
        try:
            choice = int(input("Enter choice: "))

            #Add operation
            if choice == 1:
                title = input("Enter task: ")
                todos.append([title,False])
                print("Task added!")
            
            # #update operation
            # elif choice == 2:
            #     # if len(todos == 0):
            #     #     print("task not found")
            #     # else:
            #     #     old = int(input("Enter task to update: "))
            #     #     if old in todos:
            #     #         todos[todos.index(old)] = input("Enter new task: ")
            #     #         print("Task updated!")
            #     #     else:
            #     #         print("Task not found.")
            #     if len(todos) == 0:
            #       print("task not found")
            #     else:
            #         try:
            #             old = int(input("enter task to mark:"))
            #             if old in todos:
            #                 todos[old- 1][1] = input("Enter new task: ",False)
            #                 print("marked")
            #             else:
            #                 print("task not found")
            #         except ValueError:
            #                  print("enter valid number")
                    

            #delete operation
            elif choice == 3:
                # task = input("Enter task to delete: ")
                # if task in todos:
                #     todos.remove(task)
                #     print("Task deleted!")
                # else:
                #     print("Task not found.")
                if len(todos) == 0:
                    print("task not found")
                else:
                    try:
                        old = int(input("enter task to mark:"))
                        if old in todos:
                            todos.pop([old- 1][1])
                            print("deleted")
                        else:
                            print("task not found")
                    except ValueError:
                         print("enter valid number")

            #view operation
            elif choice == 4:
                if len(todos) == 0:
                    print("No tasks yet")
                else:
                    number = 1
                    for todo in todos:
                        if todo[1]:
                            status = "Done"
                        else:
                            status = "pending"
                        print(number, ".", todo[0],"["+status+"]")
                        number += 1
            #Mark
            elif choice == 5:
                if len(todos) == 0:
                    print("task not found")
                else:
                    try:
                        number = int(input("enter task to mark:"))
                        if number >= 1 <= len(todos):
                            todos[number - 1][1] = True
                            print("marked")
                        else:
                            print("task not found")
                    except ValueError:
                        print("enter valid number")            
            #exit operation
            elif choice == 6:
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
