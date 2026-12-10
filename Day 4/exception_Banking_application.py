"""Design a simple banking application to demonstrate effective exception handling in python. 
The application wll alow users to create account, deposit money, withdraw money, and check their balance. 
introduce various custom exception and handle comon errors to ensure the applications robustness"""

bank = Bank()

while True:
    print("\n--- Banking Menu ---")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        pass
    elif choice == "2":
        pass
    elif choice == "3":
        pass
    elif choice == "4":
        pass
    elif choice == "5":
        print("Thank you for using our banking application.")
        break
    else:
        print("Invalid choice. Please try again.")  
 
    try:
        if choice == "1":
            acc = input("Enter account number: ").strip()
            amt = float(input("Enter initial deposit amount: "))
            bank.create_account(acc, amt)
        elif choice == "2":
            acc = input("Enter account number: ").strip()
            amt = float(input("Enter deposit amount: "))
            bank.deposit(acc, amt)
        elif choice == "3":
            acc = input("Enter account number: ").strip()
            amt = float(input("Enter withdrawal amount: "))
            bank.withdraw(acc, amt)
        elif choice == "4":
            acc = input("Enter account number: ").strip()
            bank.check_balance(acc)
    except ValueError:
        print("Invalid input. Please enter a valid number.")
    except InsufficientFundError as e:
        print(f"Insufficient funds: {e}")
    except (InvalidAccountError, AccountNotError, AccountExistError) as e:
        print(f"Account error: {e}")
    except BankError as e:
        print(f"Bank error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")
    