number1 = float(input("Enter the first number: "))
print("+", "-", "*", "/")
choice = input("Choose the operation: ")
number2 = float(input("Enter the second number: "))

result = None
if choice == "+":
    result = number1 + number2
elif choice == "-":
    result = number1 - number2
elif choice == "*":
    result = number1 * number2
elif choice == "/":
    if number2 != 0:
        result = number1 / number2
    else:
        print("Error: Division by zero is not allowed!")
else:
    print("Invalid operation!")

if result is not None:
    print("Result:", result)
