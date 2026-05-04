# ---------------- Simple Calculator ------------------

# ---------------- Functions ------------------
def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    if num2 == 0:
        return "Error! Division by zero."
    return num1 / num2

def average(num1, num2):
    return (num1 + num2) / 2


# ---------------- Main Program ------------------
while True:
    print("\n===== Simple Calculator =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Average")
    print("6. Exit")

    try:
        choice = int(input("Select operation (1-6): "))

        if choice == 6:
            print("Exiting calculator...... Goodbye!")
            break

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == 1:
            print(f"Result: {add(num1, num2)}")

        elif choice == 2:
            print(f"Result: {subtract(num1, num2)}")

        elif choice == 3:
            print(f"Result: {multiply(num1, num2)}")

        elif choice == 4:
            print(f"Result: {divide(num1, num2)}")

        elif choice == 5:
            print(f"Result: {average(num1, num2)}")

        else:
            print("Invalid choice! Please select between 1-6.")

    except ValueError:
        print("Invalid input! Please enter numbers only.")