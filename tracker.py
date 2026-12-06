
# Laboratory 6 - Installment 7: remembers and never crashes
# Author: Gio Cenon F. Golpo
# Description: An expense tracker with a working menu.
# Users can add expenses, view all expenses, and check
# their total spending with tax and budget verdict.

def print_banner():
    """Display the expense tracker banner."""
    print("=" * 40)
    print("EXPENSE TRACKER".center(40))
    print("Know where your money goes.".center(40))
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print("[1] Add an expense")
    print("[2] View all expenses")
    print("[3] Show total spent")
    print("[4] Exit")


def print_footer(name):
    """Display the program footer."""
    print("-" * 40)
    print("Made by: Gio Cenon F. Golpo | Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message based on the expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask until the user enters a valid number."""
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("  Please enter a number, e.g. 4.50")



def load_expenses():
    """Load saved expenses from expenses.csv."""
    expenses = []

    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                try:
                    parts = line.split(",")

                    item = parts[0]
                    amount = float(parts[1])
                    category = parts[2]

                    expense = {
                        "item": item,
                        "amount": amount,
                        "category": category
                    }

                    expenses.append(expense)

                except (ValueError, IndexError):
                    continue

        if len(expenses) == 0:
            print("No saved expenses yet.")
        else:
            print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    """Save all expenses to expenses.csv."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(
                f"{expense['item']},"
                f"{expense['amount']},"
                f"{expense['category']}\n"
            )


def add_expense(expenses):
    """Ask for expense details and add them to the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    save_expenses(expenses)

    print("  " + size_message(amount))


def show_expenses(expenses):
    """Display all expenses stored in the list."""
    if len(expenses) == 0:
        print("  No saved expenses yet.")
    else:
        for number, expense in enumerate(expenses, start=1):
            print(
                f"  {number}. {expense['item']} "
                f"({expense['category']}):\t"
                f"${expense['amount']:.2f}"
            )


def show_total(expenses, tax_percent, budget):
    """Calculate and display totals and budget verdict."""
    count = len(expenses)
    subtotal = 0.0

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    over_budget = total > budget
    left = budget - total

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent:.1f}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if over_budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the expense tracker program."""
    print_banner()

    expenses = load_expenses()

    name = input("\nWhat's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    while True:
        print_menu()

        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"Goodbye, {name}!")
            break

        else:
            print("  Please choose 1, 2, 3 or 4.")

    print_footer(name)


main()
