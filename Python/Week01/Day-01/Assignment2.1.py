"""
Develop a calculator to take any two numbers from user and perform the
operations on those two numbers (operations to be performed are chosen by user)

"""

num1 = int(input("Enter First Number:"))
num2 = int(input("Enter Second Number:"))
operation = input("Enter the operation you want to perform (+ , - , / , *):")
try:
    if operation == "+":
        addition = num1 + num2
        print(f"The addition of the two numbers is: {addition}")
    elif operation == "-":
        substraction = num1 - num2
        print(f"The subtraction of two numbers is: {substraction}")
    elif operation == "/":
        division = num1 / num2
        print(f"The division of two numbers is: {division}")
    elif operation == "*":
        multiplication = num1 * num2
        print(f"The multiplication of two numbers is: {multiplication}")
    else:
        print(f"Operation not found please provide valid operation")

except ZeroDivisionError:
    print("Number can not be divided by zero")

except ValueError:
    print("Enter a valid number.")
