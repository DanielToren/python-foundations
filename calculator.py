def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Denominator cannot be zero.")
    return a / b
while True:
    first = (input("Enter first number (or q to quit): "))
    if first == "q":
        print("Goodbye!")
        break
    n1 = float(first)
    n2 = float(input("Enter second number: "))
    operation = input("Choose operation (+, -, *, /): ")
    try:
        if operation == '+':
            result = add(n1, n2)
        elif operation == '-':
            result = subtract(n1, n2)
        elif operation == '*':
            result = multiply(n1, n2)
        elif operation == '/':
            result = divide(n1, n2)
        else:
            print("Invalid operation.")
            result = None
        print(f"The result of {n1} {operation} {n2} = {result}")
    except ValueError as e:
        print(f"Error: {e}")
