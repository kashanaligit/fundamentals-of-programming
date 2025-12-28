try:
    num1 = int(input("Enter the first number:\n"))
    num2 = int(input("Enter the second number:\n"))
    try:
        result = round(num1 / num2, 2)
        print(f"The result is {result}")
    except ZeroDivisionError:
        print(f"Error: {num1} cannot be divided by 0.")
except ValueError:
    print("Error: both inputs should be numbers.")