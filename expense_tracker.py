import csv
from datetime import datetime

expenses = []

print("===== EXPENSE TRACKER =====")

while True:
    date = input("Enter date (YYYY-MM-DD): ")

    # Check date format
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Please use YYYY-MM-DD.")
        continue

    category = input("Enter expense category: ").strip()

    if not category:
        print("Category cannot be empty!")
        continue

    # Check amount
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero!")
            continue
    except ValueError:
        print("Invalid amount! Enter a number.")
        continue

    # Store expense as a dictionary
    expense = {
        "date": date,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    print("Expense recorded successfully!")

    more = input("Do you want to add another expense? (yes/no): ").lower()

    if more != "yes":
        break

# Write expenses into CSV file
with open("expenses.csv", "w", newline="") as file:
    fieldnames = ["date", "category", "amount"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(expenses)

# Calculate spending by category
totals = {}

for expense in expenses:
    category = expense["category"]
    amount = expense["amount"]

    if category in totals:
        totals[category] += amount
    else:
        totals[category] = amount

# Display category totals
print("\n===== SPENDING BY CATEGORY =====")

for category, total in totals.items():
    print(category, ":", round(total, 2))

print("\nTotal expenses recorded:", len(expenses))
print("Expenses saved successfully to expenses.csv!")
