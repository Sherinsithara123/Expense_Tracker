import mysql.connector

conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="root",
    database="expense_db",
    port=3306,
    use_pure=True
) 

cursor=conn.cursor()

#ADD EXPENSE
def add_expense():
    Expense_id = int(input("Enter expense id : "))
    Amount_spend = float(input("Enter the amount : "))
    Date_ = input("Enter the date (YYYY-MM-DD) : ")
    Category_id = int(input("Enter Category id :"))
    Payment_method = input("Enter Payment Method : ")

    
    query = "INSERT INTO Expenses (Expense_id,Amount_spend,Date_,Category_id,Payment_method) VALUES (%s, %s, %s, %s, %s)"
    values = (Expense_id,Amount_spend,Date_,Category_id,Payment_method)
    cursor.execute(query,values)
    conn.commit()
    print("Expense added Successfully!!!")

#ADD CATEGORY
def add_category():
    Category_id = int(input("Enter Category id : "))
    Category_name = input("Enter Category name : ")

    query = "INSERT INTO Categories (Category_id,Category_name) VALUES (%s, %s)"
    values = (Category_id,Category_name)
    cursor.execute(query,values)
    conn.commit()
    print("Category added Successfully!!!")

#View all Expenses
def view_expenses():
    query = """SELECT e.Expense_id,e.Amount_spend,e.Date_,c.Category_name,e.Payment_method FROM Expenses e JOIN Categories c ON e.Category_id = c.Category_id"""
    cursor.execute(query)
    Expenses = cursor.fetchall()

    if not Expenses:
        print("No Expenses Found")
        return

    print("\n---------- ALL EXPENSES ----------")

    for expense in Expenses:
        print("Expense ID    :", expense[0])
        print("Amount        :", expense[1])
        print("Date          :", expense[2])
        print("Category      :", expense[3])
        print("Payment Method:", expense[4])
        print("----------------------------------")

#View total spending for a month
def monthly_total():
    year = int(input("Enter the year : "))
    month = int(input("Enter the month(1-12) : "))

    query="""SELECT SUM(Amount_spend) FROM Expenses WHERE YEAR(Date_)=%s AND MONTH(Date_)=%s"""
    cursor.execute(query,(year,month))
    result = cursor.fetchone()

    total = result[0]

    if total is None:
        total=0
    print("Total Amount Spended : ",total)

#View Spending by category :
def category_spending():
    year = int(input("Enter the year : "))
    month = int(input("Enter the month(1-12) : "))
    Category_name = input("Enter the Category : ") 

    query = """SELECT SUM(e.Amount_spend) FROM Expenses e JOIN Categories c ON e.Category_id = c.Category_id WHERE c.Category_name = %s AND YEAR(e.Date_) = %s AND MONTH(e.Date_) = %s"""
    values = (Category_name,year,month)
    cursor.execute(query,values)
    result = cursor.fetchone()

    total = result[0]

    if total is None:
        total = 0

    print("Total Spending On",Category_name,":",total)


#Main Menu
while True:
    print("\n========== DAILY EXPENSE TRACKER ==========")
    print("1. Add New Expense")
    print("2. Add New Category")
    print("3. View All Expenses")
    print("4. View Total Spending for a Month")
    print("5. View Spending by Category")
    print("6. Exit")
    print("============================================")

    choice = input("Enter your Choice number : ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        add_category()

    elif choice == "3":
        view_expenses()

    elif choice == "4":
        monthly_total()

    elif choice == "5":
        category_spending()

    elif choice == "6":
        print("Thank you for using Expense Tracker System :) ")
        break

    else:
        print("INVALID CHOICE")

cursor.close()
conn.close()