# =========EXPENSE TRACKER USING MENU ==========

from expense3 import add_expense, view_expense, count_expenses, calculate_category_total,get_expense_by_category, search_expenses, calculate_total, delete_expense,load_expenses, save_expenses, update_expense
def display_menu():
    print(f"============EXPENSE TRACKER===========")
    print("1. Add expense")
    print("2 .  View Expenses")
    print("3. delete expenses")
    print("4. Search expenses")
    print("5. Calculate total expenditure..")
    print("6. Calculate total expenditure by category..")
    print("7. Exit")
    print("8 . Update an expense")


while True:
    display_menu()
    expenses = load_expenses()
    try :
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("invalid value choice .Please enter a number between 1 and 7")

    
    if choice == 1:
        print("Add expense to tracker ")
        # Handle invalid inputs 
        while True:
            try:
                amount =float(input("Enter expse amount: "))
                if amount <= 0:
                    raise ValueError("Amount cannot be less than zero")
                    continue 
                
                break
            except ValueError:
                print("Invalid amount. Please enter a number ")

        while True:
            category = input("Enter name of the category: ")
            if not category.strip():
                print("Category cannot be empty.")
                continue
            category = category.strip()
            break

        while True:
            description = input("Enter description fo your expense: ")
            if not description.strip():
                print("Description cannot be empty.")
                continue

            description = description.strip()
            break
        try:
            message = add_expense(expenses, amount , category, description)
            print(message)
            
        except ValueError as error:
                 print("Error:", error )

       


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
    elif choice ==8 :
        print("updating expense")
        updated_id = int(input("Enter id of expense  to update: "))
        new_amount =float( input("Enter the new amount: "))
        new_category = input("enter a new category:  ")
        new_description = input("Enter new description: ")

        result = update_expense(expenses, updated_id, new_amount, new_category,new_description)
        print(result)
        


    else:
        print('invalid choice ')
            




