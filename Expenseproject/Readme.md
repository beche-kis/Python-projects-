# ============EXPENSE TRACKER===========
1. Add expense
2. Vew expenses 
3. Calculate total
4. Search expenses 
5. Delete expense
6. Exit

Expense 
- ID
- Category
- Amount
- Date 
- Description

```bash
python expense.py
```

### Output
```text
Expenses  [{'id': 1, 'amount': 500, 'description': 'Lunch', 'category': 'Food'}, {'id': 2, 'amount': 200, 'description': 'Bus fare', 'category': 'Transport'}, {'id': 3, 'amount': 1000, 'description': 'Groceries', 'category': 'Shopping'}, {'id': 4, 'amount': 300, 'description': 'Dinner', 'category': 'Food'}, {'id': 5, 'amount': 150, 'description': 'Taxi Fare', 'category': 'Transport'}]
Total Expenditure 2150
Total by category   800
Expense by category 2
Similar expenses  [{'id': 2, 'amount': 200, 'description': 'Bus fare', 'category': 'Transport'}, {'id': 5, 'amount': 150, 'description': 'Taxi Fare', 'category': 'Transport'}]
Expense deleted successfully 
[{'id': 2, 'amount': 200, 'description': 'Bus fare', 'category': 'Transport'}, {'id': 3, 'amount': 1000, 'description': 'Groceries', 'category': 'Shopping'}, {'id': 4, 'amount': 300, 'description': 'Dinner', 'category': 'Food'}, {'id': 5, 'amount': 150, 'description': 'Taxi Fare', 'category': 'Transport'}]
Expenses found
  [{'id': 2, 'amount': 200, 'description': 'Bus fare', 'category': 'Transport'}, {'id': 5, 'amount': 150, 'description': 'Taxi Fare', 'category': 'Transport'}]

 ------ EXPENSE RECORDS -----
 Expense ID : 2 |Amount : 200 | Category : Transport |Description : Bus fare
 Expense ID : 3 |Amount : 1000 | Category : Shopping |Description : Groceries
 Expense ID : 4 |Amount : 300 | Category : Food |Description : Dinner
 Expense ID : 5 |Amount : 150 | Category : Transport |Description : Taxi Fare
```

### Files
expense.py - basic expense file 
expense2.py - User can add , delete, update files in menus 
expnsejson.py --- Creates expense.json file used to store data 
