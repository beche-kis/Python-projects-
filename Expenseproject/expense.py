# expense -- id amount category, description
#  add_expense, view_expenses, calculate_total(), calculate_category_total(),
#  count_expenses() , get_expenses_by_category(),
# delete_expense() , serch,expense()

expenses =[]

def add_expense(expenses, amount, category, description):

    if amount <= 0:
        raise ValueError("Amount cannot be less tahn zero")
    expense  = {
        "id" : len(expenses) + 1,
        "amount" : amount,
        "description" : description,
        "category" : category
    }
    expenses.append(expense)

    return expenses 


add_expense(expenses, 500, "Food", "Lunch")
add_expense(expenses, 200, "Transport", "Bus fare")
add_expense(expenses, 1000, "Shopping", "Groceries")
add_expense(expenses, 300, "Food", "Dinner")
add_expense(expenses, 150, "Transport", "Taxi Fare")

print("Expenses ", expenses)

def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total += expense['amount']
    return total

print("Total Expenditure" , calculate_total(expenses))


def calculate_category_total(expenses , category):
    total = 0

    for expense in expenses:
        if expense['category'] == category:
            total += expense['amount']
    return  total 

result = calculate_category_total(expenses , "Food")
print ("Total by category  ", result)


def count_expenses(expenses, category):
    count = 0
    for expense in expenses:
        if expense['category'] == category:
            count += 1

    return count

result = count_expenses(expenses, 'Food')
print("Expense by category" , result)

def get_expense_by_category(expenses, category):
    filtered_expenses =[]
    for expense in expenses:
        if category.lower() == expense['category'].lower():
            filtered_expenses.append(expense)
    return filtered_expenses

result = get_expense_by_category(expenses, 'transport')
print("Similar expenses ", result)

def delete_expense(expenses, expense_id):
    for expense in expenses:
        if expense_id == expense['id']:
            expenses.remove(expense)
            return 'Expense deleted successfully '
    return  "Expense not found ", expenses

result = delete_expense(expenses , 1)
print(result  )
print(expenses)


def search_expenses(expenses, keyword):
    matching_expenses =[]
    for expense in expenses :
        if keyword.lower() in expense.get('description', '').lower():
            matching_expenses.append(expense)
    return matching_expenses

result = search_expenses(expenses,"FARE" )
print("Expenses found\n " , result)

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

view_expense(expenses)
