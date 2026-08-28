def add(x: float, y: float) -> float:
    """Return the sum of x and y."""
    return x + y

def subtract(x: float, y: float) -> float:
    """Return the difference of x and y."""
    return x - y

def multiply(x: float, y: float) -> float:
    """Return the product of x and y."""
    return x * y

def divide(x: float, y: float) -> float | str:
    """Return the quotient of x and y. Returns an error message on division by zero."""
    if y == 0:
        return "Error! Division by zero."
    return x / y

def main():
    print("Welcome to the Python Calculator!")
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    while True:
        choice = input("Enter choice (1/2/3/4) or 'q' to quit: ").strip()
        if choice.lower() == 'q':
            print("Exiting calculator. Goodbye!")
            break

        if choice in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter numbers only.")
                continue

            if choice == '1':
                print(f"Result: {num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                print(f"Result: {num1} / {num2} = {divide(num1, num2)}")
        else:
            print("Invalid input. Please choose a valid operation (1-4) or 'q' to quit.")
        print("-" * 30)

if __name__ == "__main__":
    main()
