"""
Phase 8: Collections - Solutions
==================================
Full solutions to all exercises. Try to solve them yourself
before looking here!
"""


# ============================================================
# SOLUTION 1: Student Marks System
# ============================================================

def student_marks_system():
    print("--- Student Marks System ---")
    students = {}

    while True:
        print("\n--- Menu ---")
        print("1. Add student")
        print("2. View all students")
        print("3. Find student")
        print("4. Class average")
        print("5. Find topper")
        print("6. Exit")

        choice = input("\nEnter choice (1-6): ")

        if choice == "1":
            name = input("Enter student name: ")
            marks = float(input("Enter marks: "))
            students[name] = marks
            print(f"✓ {name} added with marks {marks}")

        elif choice == "2":
            if not students:
                print("No students yet!")
            else:
                print(f"\n{'Name':<15} {'Marks':>8}")
                print("-" * 25)
                for name, marks in students.items():
                    print(f"{name:<15} {marks:>8.1f}")
                print(f"\nTotal students: {len(students)}")

        elif choice == "3":
            name = input("Enter student name to find: ")
            if name in students:
                print(f"{name}'s marks: {students[name]}")
            else:
                print(f"Student '{name}' not found.")

        elif choice == "4":
            if not students:
                print("No students yet!")
            else:
                avg = sum(students.values()) / len(students)
                print(f"Class average: {avg:.2f}")

        elif choice == "5":
            if not students:
                print("No students yet!")
            else:
                topper = max(students, key=students.get)
                print(f"Topper: {topper} with {students[topper]} marks 🏆")

        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


# ============================================================
# SOLUTION 2: Contact Book
# ============================================================

def contact_book():
    print("--- Contact Book ---")
    contacts = {}

    while True:
        print("\n--- Contact Book Menu ---")
        print("1. Add contact")
        print("2. Search contact")
        print("3. Delete contact")
        print("4. Display all contacts")
        print("5. Exit")

        choice = input("\nEnter choice (1-5): ")

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            email = input("Enter email: ")
            contacts[name] = {"phone": phone, "email": email}
            print(f"✓ Contact '{name}' added!")

        elif choice == "2":
            search = input("Enter name to search: ")
            # Case-insensitive search
            found = False
            for name, info in contacts.items():
                if name.lower() == search.lower():
                    print(f"\n📇 {name}")
                    print(f"   Phone: {info['phone']}")
                    print(f"   Email: {info['email']}")
                    found = True
                    break
            if not found:
                print(f"Contact '{search}' not found.")

        elif choice == "3":
            name = input("Enter name to delete: ")
            # Case-insensitive search for deletion
            to_delete = None
            for key in contacts:
                if key.lower() == name.lower():
                    to_delete = key
                    break
            if to_delete:
                del contacts[to_delete]
                print(f"✓ Contact '{to_delete}' deleted.")
            else:
                print(f"Contact '{name}' not found.")

        elif choice == "4":
            if not contacts:
                print("No contacts yet!")
            else:
                print(f"\n{'Name':<15} {'Phone':<15} {'Email':<25}")
                print("-" * 55)
                for name, info in contacts.items():
                    print(f"{name:<15} {info['phone']:<15} {info['email']:<25}")
                print(f"\nTotal contacts: {len(contacts)}")

        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


# ============================================================
# SOLUTION 3: Inventory Tracker
# ============================================================

def inventory_tracker():
    print("--- Inventory Tracker ---")
    inventory = {}

    while True:
        print("\n--- Inventory Menu ---")
        print("1. Add item")
        print("2. Update quantity")
        print("3. View all items")
        print("4. Search item")
        print("5. Total inventory value")
        print("6. Low stock items")
        print("7. Exit")

        choice = input("\nEnter choice (1-7): ")

        if choice == "1":
            name = input("Enter item name: ")
            quantity = int(input("Enter quantity: "))
            price = float(input("Enter price per unit: ₹"))
            inventory[name] = {"quantity": quantity, "price": price}
            print(f"✓ '{name}' added to inventory.")

        elif choice == "2":
            name = input("Enter item name: ")
            if name in inventory:
                print(f"Current quantity: {inventory[name]['quantity']}")
                action = input("Add or Remove stock? (add/remove): ").lower()
                amount = int(input("Enter amount: "))

                if action == "add":
                    inventory[name]["quantity"] += amount
                    print(f"✓ Added {amount}. New quantity: {inventory[name]['quantity']}")
                elif action == "remove":
                    if amount > inventory[name]["quantity"]:
                        print(f"Error: Only {inventory[name]['quantity']} in stock!")
                    else:
                        inventory[name]["quantity"] -= amount
                        print(f"✓ Removed {amount}. New quantity: {inventory[name]['quantity']}")
                else:
                    print("Invalid action.")
            else:
                print(f"Item '{name}' not found.")

        elif choice == "3":
            if not inventory:
                print("Inventory is empty!")
            else:
                print(f"\n{'Item':<15} {'Qty':>6} {'Price':>10} {'Value':>12}")
                print("-" * 45)
                for name, info in inventory.items():
                    value = info["quantity"] * info["price"]
                    print(f"{name:<15} {info['quantity']:>6} ₹{info['price']:>8.2f} ₹{value:>10.2f}")

        elif choice == "4":
            name = input("Enter item name: ")
            if name in inventory:
                info = inventory[name]
                value = info["quantity"] * info["price"]
                print(f"\n📦 {name}")
                print(f"   Quantity: {info['quantity']}")
                print(f"   Price:    ₹{info['price']:.2f}")
                print(f"   Value:    ₹{value:.2f}")
            else:
                print(f"Item '{name}' not found.")

        elif choice == "5":
            if not inventory:
                print("Inventory is empty!")
            else:
                total = sum(
                    info["quantity"] * info["price"]
                    for info in inventory.values()
                )
                print(f"\n💰 Total inventory value: ₹{total:.2f}")

        elif choice == "6":
            low_stock = {
                name: info
                for name, info in inventory.items()
                if info["quantity"] < 5
            }
            if not low_stock:
                print("No items are low in stock!")
            else:
                print("\n⚠️ Low stock items (quantity < 5):")
                for name, info in low_stock.items():
                    print(f"  {name}: {info['quantity']} remaining")

        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


# ============================================================
# SOLUTION 4: Remove Duplicates from a List
# ============================================================

def remove_duplicates():
    print("--- Remove Duplicates ---")
    numbers = [4, 2, 7, 2, 4, 1, 7, 8, 1, 3]
    print(f"Original: {numbers}")

    seen = set()
    unique = []
    for num in numbers:
        if num not in seen:
            unique.append(num)
            seen.add(num)

    print(f"Unique (order preserved): {unique}")

    # Compare with set() which doesn't preserve order
    print(f"Using set() (unordered):  {set(numbers)}")


# ============================================================
# SOLUTION 5: Frequency Counter
# ============================================================

def frequency_counter():
    print("--- Frequency Counter ---")
    items = ["apple", "banana", "apple", "cherry", "banana", "apple",
             "mango", "cherry", "banana", "apple"]
    print(f"Items: {items}")

    # Count frequency
    freq = {}
    for item in items:
        freq[item] = freq.get(item, 0) + 1

    # Sort by frequency (descending)
    sorted_items = sorted(freq.items(), key=lambda x: x[1], reverse=True)

    # Display with bar chart
    print(f"\n{'Item':<12} {'Count':>5} Bar")
    print("-" * 35)
    for item, count in sorted_items:
        bar = "█" * count
        print(f"{item:<12} {count:>5} {bar}")

    print(f"\nTotal items: {len(items)}")
    print(f"Unique items: {len(freq)}")

    # Bonus: Word frequency in a sentence
    print("\n--- Word Frequency ---")
    sentence = "the cat sat on the mat and the cat ate the food"
    words = sentence.lower().split()
    word_freq = {}
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1

    sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
    print(f"Sentence: '{sentence}'")
    for word, count in sorted_words:
        print(f"  '{word}': {count}")


# ============================================================
# SOLUTION 6: Shopping List Manager
# ============================================================

def shopping_list_manager():
    print("--- Shopping List Manager ---")
    shopping_list = []

    while True:
        print("\n--- Shopping List Menu ---")
        print("1. Add item")
        print("2. Remove item")
        print("3. Mark as bought")
        print("4. View all items")
        print("5. View pending items")
        print("6. Clear bought items")
        print("7. Exit")

        choice = input("\nEnter choice (1-7): ")

        if choice == "1":
            item_name = input("Enter item name: ")
            qty_input = input("Enter quantity (default 1): ")
            quantity = int(qty_input) if qty_input else 1
            shopping_list.append({
                "item": item_name,
                "quantity": quantity,
                "bought": False
            })
            print(f"✓ Added '{item_name}' (x{quantity})")

        elif choice == "2":
            if not shopping_list:
                print("Shopping list is empty!")
                continue
            # Show list first
            for i, entry in enumerate(shopping_list, 1):
                status = "✓" if entry["bought"] else " "
                print(f"  {i}. [{status}] {entry['item']} (x{entry['quantity']})")
            idx = int(input("Enter item number to remove: ")) - 1
            if 0 <= idx < len(shopping_list):
                removed = shopping_list.pop(idx)
                print(f"✓ Removed '{removed['item']}'")
            else:
                print("Invalid number.")

        elif choice == "3":
            if not shopping_list:
                print("Shopping list is empty!")
                continue
            # Show pending items
            pending = [(i, entry) for i, entry in enumerate(shopping_list) if not entry["bought"]]
            if not pending:
                print("All items are already bought!")
                continue
            for idx, entry in pending:
                print(f"  {idx + 1}. {entry['item']} (x{entry['quantity']})")
            item_num = int(input("Enter item number to mark as bought: ")) - 1
            if 0 <= item_num < len(shopping_list):
                shopping_list[item_num]["bought"] = True
                print(f"✓ '{shopping_list[item_num]['item']}' marked as bought!")
            else:
                print("Invalid number.")

        elif choice == "4":
            if not shopping_list:
                print("Shopping list is empty!")
            else:
                print("\n🛒 Shopping List:")
                for i, entry in enumerate(shopping_list, 1):
                    status = "✓" if entry["bought"] else " "
                    print(f"  {i}. [{status}] {entry['item']} (x{entry['quantity']})")
                bought_count = sum(1 for e in shopping_list if e["bought"])
                print(f"\n  {bought_count}/{len(shopping_list)} items bought")

        elif choice == "5":
            pending = [e for e in shopping_list if not e["bought"]]
            if not pending:
                print("All items have been bought! 🎉")
            else:
                print("\n📋 Pending Items:")
                for i, entry in enumerate(pending, 1):
                    print(f"  {i}. {entry['item']} (x{entry['quantity']})")

        elif choice == "6":
            before = len(shopping_list)
            shopping_list = [e for e in shopping_list if not e["bought"]]
            removed_count = before - len(shopping_list)
            print(f"✓ Cleared {removed_count} bought item(s).")

        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


# ============================================================
# SOLUTION 7: Set Operations Challenge
# ============================================================

def set_operations_challenge():
    print("--- Set Operations Challenge ---")
    math_students = {"Alice", "Bob", "Charlie", "Diana", "Eve"}
    science_students = {"Bob", "Diana", "Frank", "Grace"}
    english_students = {"Alice", "Charlie", "Eve", "Frank", "Henry"}

    print(f"Math:    {math_students}")
    print(f"Science: {science_students}")
    print(f"English: {english_students}")
    print()

    # 1. Students in ALL three courses
    all_three = math_students & science_students & english_students
    print(f"1. In ALL three courses: {all_three}")

    # 2. Students in Math OR Science but not both
    math_or_science_not_both = math_students ^ science_students
    print(f"2. Math OR Science (not both): {math_or_science_not_both}")

    # 3. All unique students
    all_students = math_students | science_students | english_students
    print(f"3. All unique students: {all_students}")
    print(f"   Total unique students: {len(all_students)}")

    # 4. Math students NOT in English
    math_not_english = math_students - english_students
    print(f"4. Math but NOT English: {math_not_english}")

    # 5. Students in exactly two courses
    # A student is in exactly 2 courses if they're in at least 2 but not all 3
    in_at_least_two = (
        (math_students & science_students) |
        (math_students & english_students) |
        (science_students & english_students)
    )
    in_all_three = math_students & science_students & english_students
    in_exactly_two = in_at_least_two - in_all_three
    print(f"5. In exactly two courses: {in_exactly_two}")

    # Bonus: Which courses each student is in
    print("\n--- Student Course Summary ---")
    for student in sorted(all_students):
        courses = []
        if student in math_students:
            courses.append("Math")
        if student in science_students:
            courses.append("Science")
        if student in english_students:
            courses.append("English")
        print(f"  {student:10}: {', '.join(courses)} ({len(courses)} course{'s' if len(courses) > 1 else ''})")


# ============================================================
# Run the solutions — uncomment the ones you want to test
# ============================================================
if __name__ == "__main__":
    # Uncomment one at a time to test:

    # student_marks_system()
    # contact_book()
    # inventory_tracker()
    # remove_duplicates()
    # frequency_counter()
    # shopping_list_manager()
    # set_operations_challenge()

    print("Uncomment the solutions in the main block to test them!")
