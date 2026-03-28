
# Simple Calculator

# take numbers from user

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# take operation from user
op = input("Enter operation (+, -, *, /): ")

# perform calculation
if op == "+":
    print("Result =", num1 + num2)

elif op == "-":
    print("Result =", num1 - num2)

elif op == "*":
    print("Result =", num1 * num2)

elif op == "/":
    print("Result =", num1 / num2)

else:
    print("Invalid operation")