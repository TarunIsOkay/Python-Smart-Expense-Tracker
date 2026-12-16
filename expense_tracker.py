# Data Storing

expense = {}
budget = float(input("Enter your budget"))
# User Inputs Interface
running = True

while running:
    print("    ")
    print("================================")
    print("        EXPENSE TRACKER          ")
    print("================================")
    print("           ")
    print(" 1. Add Expense \n 2. View Expenses \n 3. Total Spending \n 4. Exit")
    print("           ")
    choice = int(input("Enter your choice here : "))

    # Logic for our project

    if choice == 1:
        expense_name = input("Enter the name for your expense : ")
        expense_amount = float(input("Enter the amount of your expense : "))
        
        if expense_amount <= 0:
            print("Error : Expenses cannot be in Negative Value or Zeroes")
        else:
            expense[expense_name] = expense_amount
            print(expense)

    elif choice == 2:
        if not expense:
            print("No Expenses added yet")
        else:
            for expense_name, expense_amount in expense.items():
                print(expense_name," = $ ",expense_amount)
    elif choice == 3:
        total = 0

        for expense_name, expense_amount in expense.items():
            total += expense_amount

        print("Your total expenses are:", total)

        if total > budget:
            print("You exceeded your budget this month")
        else:
            remaining = budget - total
            print("Your remaining budget is" , remaining)
    elif choice == 4:
        running = False
        print("Exit selected")
    else:
        print("Invalid Choice")
