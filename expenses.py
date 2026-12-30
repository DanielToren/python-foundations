expenses = {}
while True:
    category = input("Enter expense category (or q to finish): ")
    if category == "q":
        break
    amount = float(input("Enter amount: "))
    if category in expenses:
        expenses[category] += amount
    else:
        expenses[category] = amount
total = 0
for category, amount in expenses.items():
    print(f"{category}: {amount}")
    total += amount
print(f"total: {total}")
