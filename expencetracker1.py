
import json

def load_expenses():
    try:
        with open("expenses.json") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_expenses():
    with open("expenses.json", "w") as f:
        json.dump(total_expense, f)

        

categories=["food","transfer","travel","medical","miscellaneous"]
total_expense=load_expenses()

def add_expense():
 expence=float(input("enter the amount "))
 expencetype=str(input("enter what you spend it on")).strip().lower()
 if expencetype in categories:
    total_expense[expencetype] = total_expense.get(expencetype, 0) + expence
     save_expenses()
    print (f"you spent {expence} on {expencetype}")
 else:
     print("invalid category. Please choose from the following: food, transfer, travel, medical, miscellaneous.")




def view_expense():
   print("Total expenses by category:")
   for categories in total_expense:
        print(f"{categories}: {total_expense[categories]}")
   print(f"Total expenses: {sum(total_expense.values())}")
   print(f"Total expenses AVERAGE: {sum(total_expense.values()) / len(total_expense) if total_expense else 0}")

def main():
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expense()
        elif choice == '3':
            print("Exiting the Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")



main()
