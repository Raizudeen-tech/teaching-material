import json
import os

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r') as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, 'w') as f:
        json.dump(expenses, f, indent=4)

def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount!")
        return
        
    category = input("Enter category (e.g., Food, Transport, Utilities): ")
    description = input("Enter description: ")
    
    expense = {
        "amount": amount,
        "category": category,
        "description": description
    }
    
    expenses.append(expense)
    print("Expense added successfully!")

def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
        
    print("\n--- All Expenses ---")
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. ${exp['amount']:.2f} | {exp['category']} | {exp['description']}")

def show_summary(expenses):
    if not expenses:
        print("No expenses found.")
        return
        
    summary = {}
    total = 0
    
    for exp in expenses:
        cat = exp['category']
        amt = exp['amount']
        summary[cat] = summary.get(cat, 0) + amt
        total += amt
        
    print("\n--- Expense Summary ---")
    for cat, amt in summary.items():
        print(f"{cat}: ${amt:.2f}")
    print("-" * 20)
    print(f"Total: ${total:.2f}")

def main():
    expenses = load_expenses()
    
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Summary")
        print("4. Exit")
        
        choice = input("Enter choice (1-4): ")
        
        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            show_summary(expenses)
        elif choice == '4':
            save_expenses(expenses)
            print("Expenses saved. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
