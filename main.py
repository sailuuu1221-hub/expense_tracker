import sqlite3

conn = sqlite3.connect("expense.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    category TEXT,
    amount REAL,
    description TEXT
)
""")
conn.commit()

MONTHLY_BUDGET = 5000

while True:
    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search by Category")
    print("4. Search by Date Range")
    print("5. Monthly Summary")
    print("6. Budget Tracking")
    print("7. Export Report")
    print("8. Delete Expense")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        date = input("Enter Date (YYYY-MM-DD): ")
        category = input("Enter Category (Food/Transport/Utilities/Entertainment): ")
        amount = float(input("Enter Amount: "))
        description = input("Enter Description: ")

        cur.execute(
            "INSERT INTO expenses(date, category, amount, description) VALUES (?, ?, ?, ?)",
            (date, category, amount, description)
        )
        conn.commit()

        print("Expense Added Successfully!")

    elif choice == "2":
        cur.execute("SELECT * FROM expenses ORDER BY date")

        data = cur.fetchall()

        if len(data) == 0:
            print("No Records Found")
        else:
            print("\nID | DATE | CATEGORY | AMOUNT | DESCRIPTION")
            print("-" * 60)

            for row in data:
                print(row)

    elif choice == "3":
        category = input("Enter Category: ")

        cur.execute(
            "SELECT * FROM expenses WHERE category=?",
            (category,)
        )

        data = cur.fetchall()

        if len(data) == 0:
            print("No Records Found")
        else:
            for row in data:
                print(row)

    elif choice == "4":
        start_date = input("Enter Start Date (YYYY-MM-DD): ")
        end_date = input("Enter End Date (YYYY-MM-DD): ")

        cur.execute(
            "SELECT * FROM expenses WHERE date BETWEEN ? AND ?",
            (start_date, end_date)
        )

        data = cur.fetchall()

        if len(data) == 0:
            print("No Records Found")
        else:
            for row in data:
                print(row)

    elif choice == "5":
        cur.execute("SELECT SUM(amount), AVG(amount) FROM expenses")

        result = cur.fetchone()

        total = result[0]
        average = result[1]

        if total is None:
            total = 0

        if average is None:
            average = 0

        print("\nMONTHLY SUMMARY")
        print("Total Expense =", total)
        print("Average Expense =", round(average, 2))

    elif choice == "6":
        cur.execute("SELECT SUM(amount) FROM expenses")

        total = cur.fetchone()[0]

        if total is None:
            total = 0

        print("Budget =", MONTHLY_BUDGET)
        print("Spent =", total)

        if total > MONTHLY_BUDGET:
            print("Budget Exceeded!")
        else:
            print("Within Budget")

    elif choice == "7":
        cur.execute("SELECT * FROM expenses")

        data = cur.fetchall()

        file = open("report.txt", "w")

        file.write("PERSONAL EXPENSE REPORT\n\n")

        for row in data:
            file.write(str(row) + "\n")

        file.close()

        print("Report Exported Successfully!")
        print("Saved as report.txt")

    elif choice == "8":
        expense_id = int(input("Enter Expense ID: "))

        cur.execute(
            "DELETE FROM expenses WHERE id=?",
            (expense_id,)
        )

        conn.commit()

        print("Expense Deleted Successfully!")

    elif choice == "9":
        print("Thank You")
        break

    else:
        print("Invalid Choice")