def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero!"
    return a / b

def power(a, b):
    return a ** b


def calculator():
    print("=== Simple Python Calculator ===")
    print("Operations: +  -  *  /  ^")
    
    while True:
        op = input("\nEnter operation (+, -, *, /, ^) or 'q' to quit: ")

        if op == 'q':
            print("Calculator closed.")
            break

        if op not in ['+', '-', '*', '/', '^']:
            print("Invalid operation! Try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid number! Please enter numeric values.")
            continue

        if op == '+':
            print("Result:", add(num1, num2))
        elif op == '-':
            print("Result:", subtract(num1, num2))
        elif op == '*':
            print("Result:", multiply(num1, num2))
        elif op == '/':
            print("Result:", divide(num1, num2))
        elif op == '^':
            print("Result:", power(num1, num2))


calculator()
