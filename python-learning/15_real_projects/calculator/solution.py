"""
Project 1: Calculator — Complete Solution
==========================================

A full-featured command-line calculator with history tracking.
"""


def get_number(prompt):
    """Safely get a number from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid input. Please enter a number.")


def calculate(num1, operator, num2):
    """Perform a calculation and return the result."""
    operations = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: a / b if b != 0 else None,
        "**": lambda a, b: a ** b,
        "%": lambda a, b: a % b if b != 0 else None,
    }

    if operator not in operations:
        print(f"❌ Unknown operator: '{operator}'")
        return None

    result = operations[operator](num1, num2)

    if result is None:
        print("❌ Error: Division by zero!")

    return result


def format_calculation(num1, operator, num2, result):
    """Format a calculation as a readable string."""
    # Show integers cleanly (10.0 -> 10)
    def fmt(n):
        return int(n) if n == int(n) else round(n, 6)

    return f"{fmt(num1)} {operator} {fmt(num2)} = {fmt(result)}"


def display_history(history):
    """Display all calculations in the history."""
    if not history:
        print("\n📋 History is empty.\n")
        return

    print(f"\n📋 Calculation History ({len(history)} entries)")
    print("-" * 40)
    for i, entry in enumerate(history, 1):
        print(f"  {i}. {entry}")
    print()


def calculator():
    """Main calculator function."""
    history = []
    valid_operators = ["+", "-", "*", "/", "**", "%"]

    print()
    print("🧮 CALCULATOR")
    print("=" * 30)

    while True:
        print("\nMenu:")
        print("  1. New calculation")
        print("  2. View history")
        print("  3. Clear history")
        print("  4. Exit")

        choice = input("\nChoice: ").strip()

        if choice == "1":
            # --- New calculation ---
            num1 = get_number("\nEnter first number: ")

            while True:
                print(f"Operations: {' '.join(valid_operators)}")
                operator = input("Enter operation: ").strip()

                if operator not in valid_operators:
                    print(f"❌ Invalid operator. Choose from: {', '.join(valid_operators)}")
                    continue

                num2 = get_number("Enter second number: ")
                result = calculate(num1, operator, num2)

                if result is not None:
                    calc_str = format_calculation(num1, operator, num2, result)
                    print(f"\n✅ {calc_str}")
                    history.append(calc_str)

                    # Ask to continue with result
                    cont = input(f"\nContinue with {result}? (y/n): ").strip().lower()
                    if cont == "y":
                        num1 = result
                        continue
                    else:
                        break
                else:
                    break

        elif choice == "2":
            # --- View history ---
            display_history(history)

        elif choice == "3":
            # --- Clear history ---
            history.clear()
            print("\n🗑️  History cleared!")

        elif choice == "4":
            # --- Exit ---
            print("\n👋 Goodbye! Happy calculating!")
            break

        else:
            print("❌ Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    calculator()
