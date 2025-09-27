# bank_system.py
# Bank System with Account Number & Create Account
users = {}  # account_number -> {name, password, balance}
next_account_number = 1001  # start from 1001
def create_account():
    global next_account_number
    print("\n=== Create New Account ===")
    name = input("Enter your full name: ")
    password = input("Set a password: ")
    try:
        deposit = int(input("Enter initial deposit: "))
    except ValueError:
        print(":x: Invalid amount, setting deposit = 0")
        deposit = 0
    account_number = str(next_account_number)
    users[account_number] = {
        "name": name,
        "password": password,
        "balance": deposit,
    }
    print(f"\n: Account created successfully!")
    print(f"Your Account Number: {account_number}")
    print(f"Name: {name}")
    print(f"Balance: {deposit}")
    next_account_number += 1
def login():
    print("\n=== Login ===")
    acc_no = input("Enter Account Number: ")
    password = input("Enter Password: ")
    if acc_no in users and users[acc_no]["password"] == password:
        print(f"\nWelcome {users[acc_no]['name']}! ")
        return acc_no
    else:
        print(":x: Invalid credentials.")
        return None
def check_balance(acc_no):
    print(f"Your balance is: {users[acc_no]['balance']}")
def deposit(acc_no):
    amount = int(input("Enter amount to deposit: "))
    users[acc_no]["balance"] += amount
    print(f": Deposited {amount}. New balance: {users[acc_no]['balance']}")
def withdraw(acc_no):
    amount = int(input("Enter amount to withdraw: "))
    if amount <= users[acc_no]["balance"]:
        users[acc_no]["balance"] -= amount
        print(f": Withdrew {amount}. New balance: {users[acc_no]['balance']}")
    else:
        print(":x: Insufficient funds!")
def transfer(acc_no):
    receiver = input("Enter receiver Account Number: ")
    if receiver not in users:
        print(":x: Receiver not found!")
        return
    amount = int(input("Enter amount to transfer: "))
    if amount <= users[acc_no]["balance"]:
        users[acc_no]["balance"] -= amount
        users[receiver]["balance"] += amount
        print(f": Transferred {amount} to {users[receiver]['name']}. New balance: {users[acc_no]['balance']}")
    else:
        print(":x: Insufficient funds!")
def menu(acc_no):
    while True:
        print("\n--- Menu ---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. Logout")
        choice = input("Choose an option: ")
        if choice == "1":
            check_balance(acc_no)
        elif choice == "2":
            deposit(acc_no)
        elif choice == "3":
            withdraw(acc_no)
        elif choice == "4":
            transfer(acc_no)
        elif choice == "5":
            print("Logging out...")
            break
        else:
            print(":x: Invalid option")
def main():
    print("=== ALFA Bank System ===")
    while True:
        print("\nMain Menu:")
        print("1. Login")
        print("2. Create Account")
        print("3. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            acc_no = login()
            if acc_no:
                menu(acc_no)
        elif choice == "2":
            create_account()
        elif choice == "3":
            print("Goodbye! ")
            break
        else:
            print(":x: Invalid option")
if __name__ == "__main__":
    main()
    print("Made by abdullah usmani,ayan ali & shayan ali")