# =========EXPENSE TRACKER USING MENU ==========

from expense3 import add_expense, view_expense, count_expenses, calculate_category_total,get_expense_by_category, search_expenses, calculate_total, delete_expense,load_expenses, save_expenses
def display_menu():
    print(f"============EXPENSE TRACKER===========")
    print("1. Add expense")
    print("2 .  View Expenses")
    print("3. delete expenses")
    print("4. Search expenses")
    print("5. Calculate total expenditure..")
    print("6. Calculate total expenditure by category..")
    print("7. Exit")


while True:
    display_menu()
    expenses = load_expenses()

    choice = int(input("Enter your choice: "))

    
    if choice == 1:
        print("Add expense to tracker ")
        amount =float(input("Enter expse amount: "))
        category = input("Enter name of the category: ")
        description = input("Enter description fo your expense: ")
        add_expense(expenses, amount , category, description)


    elif choice ==2 :
        print("View expenses ")
        view_expense(expenses)
    elif choice == 3:
        print("deleting expenses")
        value = int(input ("Enter id number to delete: "))
        message = delete_expense(expenses, value)
        print(message)


    elif choice == 4:
        print("Searching an expense\n\n")
        exp = input("Serch by description: ")

        results = search_expenses(expenses,exp)
        if results : 
            view_expense(results)
        else:
            print("No matching results found ")



    elif choice == 5 :
        print("Calculating total expenditure")
        result = calculate_total(expenses)
        print("Total amount used is ", result)


    elif choice == 6:
        print("Calculating expenditure by category")
        category = input("Enter category:  ")


        result = calculate_category_total(expenses, category)
        print("Total cost by category ",category, result )

    elif choice == 7 : 
            print("Thank you for using Expense Tracker! ")
            break
    
    else:
        print('invalid choice ')
    




