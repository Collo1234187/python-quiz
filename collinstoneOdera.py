


while True :
    print()
    print("1.Add a task")
    print("2.view all task")
    print("3.delete a task")
    print("4.clear all the task")
    print("5.Exit")
    
    print()

    choice = int(input("enter your choice from (1-4): ")) 
    print()



    if choice == 1:
        with open("task.txt", "a") as file:
            print("please input your task:")
            content = str(input())
            file.write(content + "\n") 
        

    elif choice == 2:
        with open("task.txt", "r") as file:
            print(file.read())


    elif choice == 3:
        with open("task.txt", "r") as file:
            tasks = file.readlines()
            if  len(tasks) == 0:
                print("no task added yet")
            else:
                for i, task in enumerate(tasks,start=1):
                    print(i,task.strip())
                    print()
                task_removed = int (input("enter the task you want to remove: "))
                if  1<=task_removed<=len(task):
                    tasks.pop(task_removed-1)
                    print(f"{task} has been removed successfully")
                    with open("task.txt","w") as file:
                        file.writelines(tasks)
        
    elif choice == 4:
        with open("task.txt","w") as file:
           file.write("")
           print("the file cleared successfully")


    elif choice == 5:
        print("good bye")
        break


    else:
        print("please choose between 1-4")






    

