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
def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")  
def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            return [line.strip() for line in file]
    except FileNotFoundError:
        return []  
tasks = load_tasks()        
while True:
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Quit")
    choice = input("Choose an option: ")
    if choice == "1":
        add_task(tasks)
        save_tasks(tasks)
    elif choice == "2":
        view_tasks(tasks)
        save_tasks(tasks)
    elif choice == "3":
        remove_task(tasks)
        save_tasks(tasks)
    elif choice == "4":
        break
    else:
        print("Invalid choice")       
