# Defensive Programming – Exception Handling
# File Name calc_app.py
# Stores calculations in equations.txt, supports calculate/print history loops

file = open("equations.txt", "a")
def calculator(x, y, operation):
    if operation == "+":
        return x + y
    elif operation == "-":
        return x - y
    elif operation == "*":
        return x * y
    elif operation == "/":
        if y == 0:
            raise ZeroDivisionError("division by zero")
        return x / y
    else:
        raise ValueError("Invalid operation")

'''

def calculator(x, y, operation)
args: 
    x (int or float) : The First Number
    y (int or float) : The Second Number
operation (str) : 
    The operation to perform (+, -, *, /)
'''
options = ["calculate", "print history"]
while True:
    choice = input("Enter a choice (Calculate, Print History): ").lower().strip()
    if choice not in options:
        print("Please enter a valid option ")
        continue
    elif choice == "calculate":
        operation_list = ["+", "-", "*", "/"]
        while True:
            operation = input("Enter a operation (+, -, *, /): ").lower().strip()
            if operation in operation_list:
                break
            else:
                print("Please enter a valid operation ")
        while True:
            try:
                x = float(input("Enter a number: "))
                y = float(input("Enter a number: "))
                result = (f"{x} {operation} {y} = {calculator(x, y, operation)}")
                print(result)
                file.write(str(result).strip() + "\n")
                break
            except ValueError:
                print("Please enter a numeric value: ")
            continue
    elif choice == "print history":
        with open("equations.txt") as file:
            print("Your perivous equations:")
            print(file.read())
            break
    break