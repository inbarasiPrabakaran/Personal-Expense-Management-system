import mysql.connector

# Database connection

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="inba@19",
    database="expense_manager"
)

cursor = conn.cursor()

# Function to add expense
def add_expense():
    title = input("Enter expense title: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    date = input("Enter date (YYYY-MM-DD): ")

    sql = "INSERT INTO expenses (title, amount, category, expense_date) VALUES (%s, %s, %s, %s)"
    values = (title, amount, category, date)

    cursor.execute(sql, values)
    conn.commit()

    print("✅ Expense added successfully!")
def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    records = cursor.fetchall()

    if not records:
        print("No expenses found.")
    else:
        print("\n---- Expense List ----")
        for row in records:
            print(f"ID: {row[0]} | Title: {row[1]} | Amount: {row[2]} | Category: {row[3]} | Date: {row[4]}")
def delete_expense():
    expense_id = input("Enter Expense ID to delete: ")

    sql = "DELETE FROM expenses WHERE id = %s"
    value = (expense_id,)

    cursor.execute(sql, value)
    conn.commit()

    if cursor.rowcount > 0:
        print("✅ Expense deleted successfully!")
    else:
        print("❌ Expense not found!")
def total_expense():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    result = cursor.fetchone()

    if result[0] is not None:
        print(f"💰 Total Expense: {result[0]}")
    else:
        print("No expenses found.")
def update_expense():
    expense_id = input("Enter Expense ID to update: ")
    new_title = input("Enter new title: ")
    new_amount = float(input("Enter new amount: "))
    new_category = input("Enter new category: ")
    new_date = input("Enter new date (YYYY-MM-DD): ")

    sql = """
    UPDATE expenses 
    SET title = %s, amount = %s, category = %s, expense_date = %s
    WHERE id = %s
    """

    values = (new_title, new_amount, new_category, new_date, expense_id)

    cursor.execute(sql, values)
    conn.commit()

    if cursor.rowcount > 0:
        print("✅ Expense updated successfully!")
    else:
        print("❌ Expense not found!")
def category_wise_total():
    sql = """
    SELECT category, SUM(amount) 
    FROM expenses 
    GROUP BY category
    """

    cursor.execute(sql)
    results = cursor.fetchall()

    if not results:
        print("No expenses found.")
    else:
        print("\n📊 Category-wise Total Expense:")
        for row in results:
            print(f"Category: {row[0]} | Total: {row[1]}")
def monthly_report():
    month = input("Enter month (1-12): ")
    year = input("Enter year (YYYY): ")

    sql = """
    SELECT SUM(amount)
    FROM expenses
    WHERE MONTH(expense_date) = %s AND YEAR(expense_date) = %s
    """

    values = (month, year)

    cursor.execute(sql, values)
    result = cursor.fetchone()

    if result[0] is not None:
        print(f"\n📅 Total expense for {month}/{year}: {result[0]}")
    else:
        print("\nNo expenses found for this month.")

# Simple menu
try:
 while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Total Expense")
    print("5. Update Expense")
    print("6. Category-wise Total")
    print("7. Monthly Report")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        delete_expense()
    elif choice == "4":
        total_expense()
    elif choice == "5":
        update_expense()
    elif choice == "6":
        category_wise_total()
    elif choice == "7":
        monthly_report()
    elif choice == "8":
        break
    else:
        print("Invalid choice!")
except Exception as e:
     print("Error occurred:", e)
finally:
    conn.close()

