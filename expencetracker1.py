
import json
import datetime
import matplotlib.pyplot as plt

def load_expenses():
    try:
        with open("expenses.json") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    

def save_expenses():
    with open("expenses.json", "w") as f:
        json.dump(total_expense, f)

        
colors = ["#0A2949", '#F28E2B', '#E15759', '#76B7B2', '#59A14F']
categories=["food","transfer","travel","medical","miscellaneous"]
total_expense=load_expenses()

def add_expense():
    try:
        expense = float(input("enter the amount "))
    except ValueError:
        print("Invalid amount. Please enter a numeric value.")
        return
    if expense <= 0:
      print("Amount must be more than 0.")
      return

    expense_type = input("enter what you spend it on").strip().lower()

    if expense_type in categories:
        total_expense.append((expense_type, expense, datetime.date.today().strftime('%d-%m-%Y'), datetime.datetime.now().strftime('%H:%M:%S')))
        save_expenses()
        print(f"you spent {expense} on {expense_type}")
    else:
        print("invalid category. Please choose from the following: food, transfer, travel, medical, miscellaneous.")


def view_expense():
    category_totals = {}
    for category, amount, date, time in total_expense:
        category_totals[category] = category_totals.get(category, 0) + amount

    print("Total expenses by category:")
    for category, amount in category_totals.items():
        print(f"{category}: {amount}")

    total = sum(category_totals.values())
    print(f"Total expenses: {total}")
    print(f"Total expenses AVERAGE: {total / len(total_expense) if total_expense else 0}")


def allexpenseslist():
    for category, amount, date, time in total_expense:
        print(f"category: {category}, amount: {amount}, Date: {date}, Time: {time}")

def plot_expenses():
    category_totals = {}
    for category, amount, date, time in total_expense:
        category_totals[category] = category_totals.get(category, 0) + amount

    categories = list(category_totals.keys())
    amounts = list(category_totals.values())

    plt.pie(amounts, labels=categories, autopct='%1.1f%%', colors=colors)
    plt.axis('equal')
    plt.title('Expenses by Category') 
    plt.show()

def main():
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View All Expenses List")
        print("4. Plot Expenses")
        print("5. Exit")
        choice = input("Enter your choice (1/2/3/4/5): ").strip()

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expense()
        elif choice == '3':
            allexpenseslist()
        elif choice == '4':
            plot_expenses()
        elif choice == '5':
            print("Exiting the Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, 4, or 5.")

main()
