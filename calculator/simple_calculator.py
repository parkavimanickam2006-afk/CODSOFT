
num1 = float(input("Enter first number:"))
num2 = float(input("Enter second number:"))
print("Select Operations")
print("1.Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
choice = int(input("Enter your choice:"))

match choice:
    case 1:
        result = num1 + num2
        print("Result =",result)
    case 2:
        result = num1 - num2
        print("Result =",result)
    case 3:
        result = num1 * num2
        print("Reuslt =",result)
    case 4:
        if num2!=0:
            result = num1 / num2
            print("Result =",result)
        else:
            print("Error: Division by zero is not allowed")
    case 5:
            print("Invalid choice")