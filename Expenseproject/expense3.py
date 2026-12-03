# expense -- id amount category, description
#  add_expense, view_expenses, calculate_total(), calculate_category_total(),
#  count_expenses() , get_expenses_by_category(),
# delete_expense() , serch,expense()
# file handling 

import json 

# helper functions 
def load_expenses():
    try:   
        with open("expense.json","r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print( "Invalid json format fund in the file ")
        return []
    
# saving expenses to a file 
def save_expenses(expenses):
    with open("expense.json", "w") as file:
        json.dump(expenses, file, indent = 4)




def add_expense(expenses, amount, category, description):
                           
    if amount <= 0:
        raise ValueError("Amount cannot be less than zero")
    if not category.strip():
        raise ValueError("Category cannot be empty")
    if not description.strip():
        raise ValueError("Description cannot be empty")
        
   
    expense  = {
        "id" : max(expense['id'] for expense in expenses ) + 1 if expenses else 1,
        "amount" : amount,
        "description" : description.strip(),
        "category" : category.strip()
    }
    expenses.append(expense)
    save_expenses(expenses)
    return expenses 





def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total += expense['amount']
    return total




def calculate_category_total(expenses , category):
    total = 0

    for expense in expenses:
        if expense['category'].lower() == category.lower():
            total += expense['amount']
    return  total 




def count_expenses(expenses, category):
    count = 0
    for expense in expenses:
        if expense['category'] == category:
            count += 1

    return count



def get_expense_by_category(expenses, category):
    filtered_expenses =[]
    for expense in expenses:
        if category.lower() == expense['category'].lower():
            filtered_expenses.append(expense)
    return filtered_expenses



def delete_expense(expenses, expense_id):
    for expense in expenses:
        if expense_id == expense['id']:
            expenses.remove(expense)
            save_expenses(expenses)
            return 'Expense deleted successfully '
    
        
    return  "Expense not found ", expenses




def search_expenses(expenses, keyword):
    matching_expenses =[]
    for expense in expenses :
        if keyword.lower() in expense.get('description', '').lower():
            matching_expenses.append(expense)
    return matching_expenses



def view_expense(expenses):
    if not expenses:
        print("No expenses recorded .")
        return 

    print("\n ------ EXPENSE RECORDS -----")

    for expense in expenses:
        print(
            f" Expense ID : {expense['id']} |"
            f"Amount : {expense['amount']} | "
            f"Category : { expense['category']} |"
            f"Description : {expense['description']}"
        )


def update_expense(expenses, expense_id, new_amount, new_category, new_description):

    for expense in expenses:
        if expense_id ==expense['id']:
            expense['amount'] = new_amount
            expense['category'] = new_category
            expense['description'] = new_description
            save_expenses(expenses)
            return "expense updated Successfully "
        # return "Expense not updated "
    return "Id not found "
    

message = update_expense(
    load_expenses(),
    3,
    450,
    "Food",
    "Dinner"
)

print(message)
view_expense(load_expenses())