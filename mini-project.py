def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is undefined."
    return a / b

def floor_divide(a, b):
    if b == 0:
        return "Error: Division by zero is undefined."
    return a // b

def modulus(a, b):
    if b == 0:
        return "Error: Division by zero is undefined."
    return a % b

def power(a, b):
    return a ** b

def show_comparisons(a, b):
    print(f"\n--- Comparison Results for {a} and {b} ---")
    print(f"{a} > {b}   : {a > b}")
    print(f"{a} < {b}   : {a < b}")
    print(f"{a} >= {b}  : {a >= b}")
    print(f"{a} <= {b}  : {a <= b}")
    print(f"{a} == {b}  : {a == b}")
    print(f"{a} != {b}  : {a != b}")

def show_logical_examples():
    print("\n--- Logical Operators Examples ---")
    val = get_safe_number("Enter a test number: ")
    
    # Demonstration of 'and'
    cond_and = (val > 0) and (val % 2 == 0)
    print(f"Is {val} positive AND even? -> {cond_and}")
    
    # Demonstration of 'or'
    cond_or = (val < 0) or (val == 0)
    print(f"Is {val} negative OR equal to 0? -> {cond_or}")
    
    # Demonstration of 'not'
    cond_not = not(val > 100)
    print(f"Is NOT ({val} > 100)? -> {cond_not}")

def get_safe_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid numerical value.")

def main():
    while True:
        print("\n" + "="*10 + " Python Calculator " + "="*10)
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Floor Division (//)")
        print("6. Modulus (%)")
        print("7. Power (**)")
        print("8. Comparison Operators")
        print("9. Logical Operators")
        print("0. Exit")
        
        choice = input("\nSelect an option (0-9): ").strip()

        if choice == '0':
            print("\nThank you for using Python Calculator. Goodbye!")
            break

        if choice in ['1', '2', '3', '4', '5', '6', '7']:
            num1 = get_safe_number("Enter first number: ")
            num2 = get_safe_number("Enter second number: ")

            if choice == '1':
                print(f"\nResult: {num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"\nResult: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"\nResult: {num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                print(f"\nResult: {num1} / {num2} = {divide(num1, num2)}")
            elif choice == '5':
                print(f"\nResult: {num1} // {num2} = {floor_divide(num1, num2)}")
            elif choice == '6':
                print(f"\nResult: {num1} % {num2} = {modulus(num1, num2)}")
            elif choice == '7':
                print(f"\nResult: {num1} ** {num2} = {power(num1, num2)}")

        elif choice == '8':
            num1 = get_safe_number("Enter first number: ")
            num2 = get_safe_number("Enter second number: ")
            show_comparisons(num1, num2)

        elif choice == '9':
            show_logical_examples()

        else:
            print("\nInvalid choice! Please select a valid number from the menu.")
            continue

        again = input("\nDo you want to calculate again? (yes/no): ").strip().lower()
        if again not in ['yes', 'y']:
            print("\nThank you for using Python Calculator. Goodbye!")
            break

if __name__ == "__main__":
    main()