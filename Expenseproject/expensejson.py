import json

expenses =[
    {'id': 1, "amount": 500, "category": "food", "description":"lunch"},
    {"id": 2, "amount": 200, "category": "Transport","description": "Bus fare"}

]
invalid_data = "{'id': 1, 'amount': 500, 'category': 'Food',}"
def add_expenses(expenses):
    with open("expenses.json", "a") as file:
        json.dump(expenses,file, indent = 4)
# testing file handling 
def save_expenses(expenses):
    with open("expenses.json", "w") as file:
        file.write(expenses)

def load_expenses():
    try:
        with open("expenses.json", 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("The expenses file contains invalid JSON")
        return []

save_expenses(invalid_data)
add_expenses(expenses)
print(load_expenses())