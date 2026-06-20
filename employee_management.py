import sqlite3
import re

# Connect to database
conn = sqlite3.connect("employee.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees(
    emp_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL
)
""")

conn.commit()


# Email validation
def is_valid_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)


# Add Employee
def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    email = input("Enter Email: ")
    department = input("Enter Department: ")
    salary = input("Enter Salary: ")

    if not is_valid_email(email):
        print("Invalid Email Format!")
        return

    try:
        cursor.execute(
            "INSERT INTO employees VALUES (?, ?, ?, ?, ?)",
            (emp_id, name, email, department, salary)
        )
        conn.commit()
        print("Employee added successfully!")

    except sqlite3.IntegrityError:
        print("Employee ID already exists!")


# View Employees
def view_employees():
    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()

    if not employees:
        print("No employees found.")
        return

    print("\n------ EMPLOYEE RECORDS ------")

    for emp in employees:
        print(f"""
Employee ID : {emp[0]}
Name        : {emp[1]}
Email       : {emp[2]}
Department  : {emp[3]}
Salary      : ₹{emp[4]}
-------------------------------
""")


# Update Employee
def update_employee():
    emp_id = input("Enter Employee ID to update: ")

    cursor.execute(
        "SELECT * FROM employees WHERE emp_id=?",
        (emp_id,)
    )

    employee = cursor.fetchone()

    if employee is None:
        print("Employee not found!")
        return

    name = input("Enter New Name: ")
    email = input("Enter New Email: ")
    department = input("Enter New Department: ")
    salary = input("Enter New Salary: ")

    if not is_valid_email(email):
        print("Invalid Email Format!")
        return

    cursor.execute("""
    UPDATE employees
    SET name=?, email=?, department=?, salary=?
    WHERE emp_id=?
    """, (name, email, department, salary, emp_id))

    conn.commit()
    print("Employee updated successfully!")


# Delete Employee
def delete_employee():
    emp_id = input("Enter Employee ID to delete: ")

    cursor.execute(
        "SELECT * FROM employees WHERE emp_id=?",
        (emp_id,)
    )

    employee = cursor.fetchone()

    if employee is None:
        print("Employee not found!")
        return

    cursor.execute(
        "DELETE FROM employees WHERE emp_id=?",
        (emp_id,)
    )

    conn.commit()

    print("Employee deleted successfully!")


# Main Menu
def main():

    while True:

        print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            update_employee()

        elif choice == "4":
            delete_employee()

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()

conn.close()