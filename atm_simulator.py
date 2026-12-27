# Simple ATM Simulator

PIN = 1234
balance = 5000


def login():
    for attempt in range(3):
        try:
            entered_pin = int(input("Enter your 4-digit PIN: "))

            if entered_pin == PIN:
                print("\nLogin Successful!")
                return True
            else:
                print("Incorrect PIN!")

        except ValueError:
            print("Invalid input! Enter numbers only.")

    print("Account temporarily locked.")
    return False


def check_balance():
    print("Available Balance: Rs.", balance)


def deposit():
    global balance

    try:
        amount = float(input("Enter deposit amount: Rs. "))

        if amount <= 0:
            print("Invalid amount!")
        else:
            balance += amount
            print("Deposit Successful!")
            check_balance()

    except ValueError:
        print("Invalid input! Enter a valid amount.")


def withdraw():
    global balance

    try:
        amount = float(input("Enter withdrawal amount: Rs. "))

        if amount <= 0:
            print("Invalid amount!")
        elif amount > balance:
            print("Insufficient Balance!")
        else:
            balance -= amount
            print("Withdrawal Successful!")
            check_balance()

    except ValueError:
        print("Invalid input! Enter a valid amount.")


def atm_menu():
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                check_balance()

            elif choice == 2:
                deposit()

            elif choice == 3:
                withdraw()

            elif choice == 4:
                print("Thank you for using ATM!")
                break

            else:
                print("Invalid choice! Select 1 to 4.")

        except ValueError:
            print("Invalid input! Enter numbers only.")


# Main Program
print("===== WELCOME TO ATM =====")

if login():
    atm_menu()