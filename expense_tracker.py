# Daily Expense Tracker

print("=== Daily Expense Tracker ===")

total = 0
count = int(input("How many expenses would you like to enter? "))

for i in range(count):
    amount = float(input(f"Enter expense #{i+1}: $"))
    total += amount

print("\nTotal spending for today: $", round(total, 2))
