# Simple Personal Finance Tracker Tool 
#Add an expense with details date , category , Discription , amount 
#view all the expense in proper format
#calculate total spending 
#exit the program gracefully when the user chooses to. 
#uses if-else , dictionaies , lists , loops 

expenses=[] 
print("Welcome to Expense Tracker 💸")

while True:
    print("\n====== MENU ======")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. Exit")

    choice=int(input("enter your choice :"))

    #1st...

    if (choice==1):
        date=input("enter Date:")
        category=input("enter the Category:(Food . Makeup , clothes , other...)")
        Discription=input("enter the discription:")
        amount=float(input("enter the amount:"))

        expense={
            "date":date,
            "category":category,
            "Discription":Discription,
            "amount":amount
        }
        expenses.append(expense)
        print("\n Done Bro. expenses added successfully...!!")

    #2nd...

    elif choice == 2:
        if len(expenses) == 0:
            print("No expenses...")
        else:
            print("This is your expenses")
            count=1
            for i in expenses:
                print(f"Number {count} -> {i['date']}, {i['category']}, {i['Discription']}, {i['amount']}")
                count += 1

    #3rd...
    elif(choice==3):
        total=0
        for i in expenses:
            total=total+i["amount"]
        print("\n total amount:", total)

    #4th...
    elif(choice==4):
        print("Thank you for using Expense Tracker ❤️")
        break
    
    else:
        print("Invalid choice")


            


