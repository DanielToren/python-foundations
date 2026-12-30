import json
expenses = {}
def save_expenses():
    try:
        with open("expenses.json", "w") as file:
            return json.dump(expenses, file)
    except FileNotFoundError:
        return {}
def view_expenses():
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
expenses = view_expenses()
while True:
    category = input("Enter expense category (or q to finish, or v to view expenses): ").strip().lower()
    if category == "q":
        break
    elif category == "v":
        print(view_expenses())
        continue
    amount = float(input("Enter amount: "))
    if category in expenses:
        expenses[category] += amount
    else:
        expenses[category] = amount
    save_expenses()
total = sum(expenses.values())
for category, amount in expenses.items():
    print(f"{category}: {amount}")
print(f"total: {total}")
