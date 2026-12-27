

# Step 1: Initialize total outside the loop
total = 0

print("================================")
print("       EXPENSE TRACKER")
print("================================")

print("Enter your expenses one by one.")
print("Type 'quit' to finish and see total spent.")

# Step 2: Continuous input loop
while True:

    user_input = input("\nEnter expense amount: ")

    # Step 3: Kill switch
    if user_input.lower() == "quit":
        break

    # Step 4: Validate input
    try:
        new_expense = int(user_input)

        # Step 5: Accumulator pattern
        total += new_expense

        print("Expense added successfully!")
        print("Current Total Spent:", total)

    except ValueError:
        print("Invalid Data! Please enter a valid number.")

# Step 6: Final output
print("\n================================")
print("          FINAL REPORT")
print("================================")
print("Total Spent: ₹", total)
print("Thank you for using Expense Tracker!")