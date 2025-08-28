employees = {
 1001: {"name": "Alice", "department": "Engineering",
"salary": 75000},
 1002: {"name": "Bob", "department": "Sales", "salary":
50000},
 1003: {"name": "Charlie", "department": "Engineering",
"salary": 80000},
 1004: {"name": "Dave", "department": "Marketing",
"salary": 60000},
 1005: {"name": "Eve", "department": "Sales", "salary":
55000}}
dept_employees = {}
for emp_id, details in employees.items():
    dept = details['department']
    if dept not in dept_employees:
        dept_employees[dept] = {}
    dept_employees[dept][emp_id] = {'name': details['name'], 'salary': details['salary']}
print (dept_employees)