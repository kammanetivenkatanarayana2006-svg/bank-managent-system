"""
🏦 BANK MANAGEMENT SYSTEM
📋 MENU OPERATIONS (Only Operations)
1️⃣ Create Account
2️⃣ Display All Accounts
3️⃣ Search Account by Account Number
4️⃣ Deposit Money
5️⃣ Withdraw Money
6️⃣ Check Balance
7️⃣ Update Account Details
8️⃣ Delete Account
9️⃣ Count Total Accounts
🔟 Exit
"""
bank = {} # to store the key value pairs key = ['ac_no'] : value : user details
print(".........WELCOME TO BANK MANAGEMENT SYSTEM.........")
def create_account():
    print("...Account Creation...")
    amount = int(input("Enter amount to create an account : "))
    if amount >= 500:
        age = int(input("Enter user age : "))
        if age >= 18:
           print("Your are eligible to create an account.")
           ac_no = int(input("Enter user account number (1-12) : "))
           if ac_no in bank:
              print(f"User account number {ac_no} is already exists.")
           else:
                name = input("Enter user name : ").capitalize()
                aadhar_no = int(input("Enter user aadhar number (1-12) : "))
                address = input("Enter user address characters (1-100) : ")
                bank[ac_no] = {'name':name,'age':age,'aadhar':aadhar_no,'address':address,'bal':amount}
                print(f" {name} Bank details added with {ac_no} successfully ")
        else:
            print(f"Not eligible for account creation Your are minor : {age}")
    else:
        print("Please enter amount greater than 500.")
def display():
    print("....Display All accounts....")
    if not bank:
        print("Bank details are not available")
        return
    print("-"*25)
    for k,v in bank.items():
        #bank[1] = {'name':venkat,'age':19}
        #key : 1 = values : {'name':venkat,'age':19}
        #key : 1 = values : v['name'] = venkat, v['age'] = 19
        print("Account No : ",k)
        print("Name : ",v['name'])
        print("Age : ",v['age'])
        print("Aadhar No : ",v['aadhar'])
        print("Address : ",v['address'])
        print("Balance : ",v['bal'])
        print("-"*25)
def search_account():
    print(".....Search Account by account number.....")
    ac_no = int(input("Enter user account no (1-12) : "))
    if ac_no in bank:
        b = bank[ac_no] #bank[1] = {'name':venkat,'age':19}
        print("-"*25)
        print("Account No : ",ac_no)
        print("Name : ",b['name'])
        print("Age : ",b['age'])
        print("Aadhar No : ",b['aadhar'])
        print("Address : ",b['address'])
        print("Balance : ",b['bal'])
        print("-"*25)
    else:
        print("user account number not found")
def deposit():
    print("....Money Deposit....")
    ac_no = int(input("Enter account number (1-12) : "))
    if ac_no in bank:
        deposit = int(input("Enter the deposit amount : ₹ "))
        if deposit > 0:
            bank[ac_no]['bal'] += deposit
            print(f"Amount deposied {deposit} Successfully")
            print(f"Remanining Balance : ",bank[ac_no]['bal'])
        else:
            print("Please enter greater than zero amount!")
    else:
        print("Account number not found")
def withdraw():
    print("....Money Withdraw....")
    ac_no = int(input("Enter the account number : "))
    if ac_no in bank:
        withdraw = int(input("Enter the withdraw amount : ₹ "))
        if withdraw <= bank[ac_no]['bal']:
            bank[ac_no]['bal'] -= withdraw
            print(f"Amount withdraw {withdraw} Successfully!")
            print(f"Remanining Balance : ",bank[ac_no]['bal'])
        else:
            print("Insufficient Balance")
    else:
        print("Account number not found")
def check_balance():
    print("....Balance Checking....")
    ac_no = int(input("Enter the account number : "))
    if ac_no in bank:
        print("Total Balance : ",bank[ac_no]['bal'])
    else:
        print("Account number not found")
def update_account_details():
    print("....Update the bank account....")
    ac_no = int(input("Enter the account number : "))
    if ac_no in bank:
        def update_name():
            name = input("Enter new user name : ").capitalize()
            bank[ac_no]['name'] = name
            print(f"New name {name} Updated Succesfully.")
        def update_address():
            address = input("Enter new address : ")
            bank[ac_no]['address'] = address
            print(f"New address {address} Updated Successfully.")
        print("-"*15)
        print("1.Update Name")
        print("2.Update Address")
        print("3.Exit")
        print("-"*15)
        try:
            choice = int(input("Enter your choice (1-3) : "))
        except ValueError:
            print("Please enter numbers only")
        if choice == 1:
            update_name()
        elif choice == 2:
            update_address()
        elif choice == 3:
            print("...Exiting...")
        else:
            print("Invalid opotion!")
    else:
        print("Account number not found")
def delete_account():
    ac_no = int(input("Enter user account number (1-12) : "))
    if ac_no in bank:
        del bank[ac_no]
        print("Account deleted Successfully")
    else:
        print("Account not found")
def all_accounts():
    if not bank:
        print("Bank users are not available")
        return
    print(f"Total Account Users : {len(bank)}")
def main():
    while True:
        print("-"*35)
        print("1. Create Account")
        print("2. Display All Accounts")
        print("3. Search Account by Account Number")
        print("4. Deposit Money")
        print("5. Withdraw Money")
        print("6. Check Balance")
        print("7. Update Account Details")
        print("8. Delete Account")
        print("9. Count Total Accounts")
        print("10. Exit")
        print("-"*35)
        try:
            choice = int(input("Enter your choice (1-10) : "))
        except ValueError:
            print("Please enter numbers only")
            continue
        if choice == 1:
            create_account()
        elif choice == 2:
            display()
        elif choice == 3:
            search_account()
        elif choice == 4:
            deposit()
        elif choice == 5:
            withdraw()
        elif choice == 6:
            check_balance()
        elif choice == 7:
            update_account_details()
        elif choice == 8:
            delete_account()
        elif choice == 9:
            all_accounts()
        elif choice == 10:
            print("Thank you for using Bank Management System")
            print("...Exiting...")
            break
        else:
            print("Invalid Option! please enter (1-10) options!")
main()

        
        
