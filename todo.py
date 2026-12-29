tasks = []
def add_task(tasks):
    task = input("What is the task? ")
    tasks.append(task)
def view_tasks(tasks):
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
def remove_task(tasks):
    number = int(input("Which number to delete? ")) 
    if 1 <= number <= len(tasks):
        tasks.pop(number - 1)
    else:
        print("Invalid task number.")            
while True:
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Quit")
    choice = input("Choose an option: ")
    if choice == "1":
        add_task(tasks)
    elif choice == "2":
        view_tasks(tasks)
    elif choice == "3":
        remove_task(tasks)
    elif choice == "4":
        break
    else:
        print("Invalid choice")       
