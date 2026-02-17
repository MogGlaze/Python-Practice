def login():
    USER = "FalseGlaceon"
    PIN = 1234

    # Username check
    while True:
        user_input = input("Welcome to the KoopaBank, Please enter your user: ")
        if user_input == USER:
            break
        else:
            print("User not found. Try again.")

    # PIN check
    attempts = 3
    while attempts > 0:
        try:
            pin_input = int(input("Enter PIN: "))
        except ValueError:
            print("Numbers only.")
            continue

        if pin_input == PIN:
            print("Login successful!\n")
            return True
        else:
            attempts -= 1
            print(f"Incorrect PIN. {attempts} tries left.")

    print("Access denied.")
    return False


def show_menu():
    print("\n--- KoopaBank Menu ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")


def atm():
    balance = 1000

    if not login():
        return

    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            print(f"Current balance: ${balance}")

        elif choice == "2":
            try:
                amount = float(input("Deposit amount: "))
                if amount > 0:
                    balance += amount
                    print(f"New balance: ${balance}")
                else:
                    print("Invalid amount.")
            except ValueError:
                print("Numbers only.")

        elif choice == "3":
            try:
                amount = float(input("Withdraw amount: "))
                if amount > balance:
                    print("Insufficient funds.")
                elif amount <= 0:
                    print("Invalid amount.")
                else:
                    balance -= amount
                    print(f"New balance: ${balance}")
            except ValueError:
                print("Numbers only.")

        elif choice == "4":
            print("Thank you for using KoopaBank!")
            break

        else:
            print("Invalid option.")


atm()
