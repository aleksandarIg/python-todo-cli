tasks = []
def add_task():
    print ("Enter your tasks (Leave empty and press enter to stop):  ")
    while True:
        task = input("")
        if task == "":
            print("Tasks successfully added")
            return
        tasks.append(task)
    
def show_tasks():
    if not tasks:
        print("list is empty")
    else:
        print("\tTASKS")
        for i,task in enumerate(tasks,1):
            print(f"{i}. {task}")

def delete_task():
    show_tasks()
    if tasks:
        try:
            index = int(input("enter the index of task u want to delete ")) - 1
            deleted = tasks.pop(index)
            print(f"Task {deleted} deleted")
        except ValueError:
            print("Enter a number not letters")
        except IndexError:
            print("enter an index thats in the list")
    else:
        print("the list is not made")
        
def main():
    load_tasks()
    while True:
        print("\nChoose option: ")
        print("------------------")
        print("1. Add tasks: ")
        print("2. show task ")
        print("3. delete_task: ")
        print("4. End \n")
        option = input("")
        if option == "1":
            add_task()
        elif option == "2":
            show_tasks()
        elif option == "3":
            delete_task()
        elif option == "4":
            with open ("tasks.txt", "w") as f:
                for task in tasks:
                    f.write(task + "\n")
            break
        else:
            print("Wrong option mate!")
    
def load_tasks():
    try:
        with open ("tasks.txt", "r") as file:
            tasks.extend([line.strip() for line in file])
    except FileNotFoundError:
        pass
main()
    
