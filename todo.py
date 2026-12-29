tasks = []
while True:
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Quit")
    choice = input("Choose an option: ")
    if choice == "1":
        task = input("What is the task? ")
        tasks.append(task)
    elif choice == "2":
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}") 
    elif choice == "3":
        number = int(input("Which number to delete? ")) 
        if 1 <= number <= len(tasks):
            tasks.pop(number - 1)
        else:
            print("Invalid task number.")
    elif choice == "4":
        break
    else:
        print("Invalid choice")       
