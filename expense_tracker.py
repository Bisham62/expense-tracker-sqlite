import sqlite3

conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    date TEXT
)
""")

print("Database and table created successfully!")


def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category: ").strip().capitalize()
    date = input("Enter date (YYYY-MM-DD): ")

    cursor.execute("""
    INSERT INTO expenses (amount, category, date)
    VALUES (?, ?, ?)
    """, (amount, category, date))

    conn.commit()
    print("Expense added!")


# Fetch data
def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    if not rows:
        print("No expenses recorded yet.")
        return

    print("\nExpenses:")
    for row in rows:
        print(row)

    total = sum(row[1] for row in rows)
    print(f"\nTotal Spending: ${total:.2f}")

    # Category-wise breakdown
    category_totals = {}
    for row in rows:
        category = row[2]
        amount = row[1]
        category_totals[category] = category_totals.get(category, 0) + amount

    print("\nCategory-wise Breakdown:")
    for category, amount in category_totals.items():
        print(f"{category}: ${amount:.2f}")

    # Monthly breakdown
    monthly_totals = {}
    for row in rows:
        date = row[3]
        month = date[:7]  # Extract YYYY-MM
        amount = row[1]
        monthly_totals[month] = monthly_totals.get(month, 0) + amount

    print("\nMonthly Breakdown:")
    for month, amount in monthly_totals.items():
        print(f"{month}: ${amount:.2f}")


    print("\n---Insights---")
    if monthly_totals:
        highest_month = max(monthly_totals, key=monthly_totals.get)
        print(f"Highest Spending Month: {highest_month} (${monthly_totals[highest_month]:.2f})")
    
    if category_totals:
        highest_category = max(category_totals, key=category_totals.get)
        print(f"Highest Spending Category: {highest_category} (${category_totals[highest_category]:.2f})")
    
while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        break
    else:
        print("Invalid choice. Please try again.")

# CLOSE AT THE END
conn.close()