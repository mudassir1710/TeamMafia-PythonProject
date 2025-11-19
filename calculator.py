def mudassir_calculator():
    print("Mudassir's Smart Calculator")

    a = input("Enter first number: ")
    if a.isdigit() or (a.replace('.', '', 1).isdigit()):
        a = float(a)
    else:
        print("Invalid input! Enter digits only.")
        return

    b = input("Enter second number: ")
    if b.isdigit() or (b.replace('.', '', 1).isdigit()):
        b = float(b)
    else:
        print("Invalid number! Enter digits only.")
        return

    operation = input("Enter operation (+, -, *, /): ")

    if operation == '+':
        print("Result:", a + b)

    elif operation == '-':
        print("Result:", a - b)

    elif operation == '*':
        print("Result:", a * b)

    elif operation == '/':
        if b != 0:
            print("Result:", a / b)
        else:
            print("Error: Division by '0' not allowed!")
    else:
        print("Error: Invalid operation!")

mudassir_calculator()