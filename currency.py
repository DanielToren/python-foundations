choice = int(input("Type 1 for shekels to dollars, 2 for dollars to shekels: "))
if choice == 1:
    answer = input("How many shekels? ")
    shekels = float(answer)
    dollars = round(shekels / 3.7, 2)
    print(f"{shekels} shekels = {dollars} dollars")
elif choice == 2:
    answer = input("How many dollars? ")
    dollars = float(answer)
    shekels = round(dollars * 3.7, 2)
    print(f"{dollars} dollars = {shekels} shekels")
else:
    print("Invalid choice")    