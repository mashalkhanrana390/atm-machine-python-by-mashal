pin=123
balance=5000

user_pin=int(input("Enter the your pin.."))

if user_pin==pin:
        print("Login Successful!")
else:
    print("Incorrect PIN!")
    
print("/====ATM MACHINE====/")
print("1.cheak balance")
print("2.deposit money")
print("3.withdraw money")
print("4.exist")


# ATM Machine Project
# Created by Mashal Khan

pin = 1234
balance = 5000

print("===== WELCOME TO ATM =====")

user_pin = int(input("Enter your PIN: "))

if user_pin == pin:

    print("\nLogin Successful!")

    while True:

        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:

            print("Your Balance:", balance)

        elif choice == 2:

            amount = int(input("Enter deposit amount: "))

            if amount > 0:
                balance += amount
                print("Money Deposited Successfully!")
                print("New Balance:", balance)
            else:
                print("Invalid Amount!")

        elif choice == 3:

            amount = int(input("Enter withdraw amount: "))

            if amount > 0 and amount <= balance:
                balance -= amount
                print("Please Collect Your Cash!")
                print("Remaining Balance:", balance)
            else:
                print("Insufficient Balance or Invalid Amount!")

        elif choice == 4:

            old_pin = int(input("Enter Old PIN: "))

            if old_pin == pin:
                pin = int(input("Enter New PIN: "))
                print("PIN Changed Successfully!")
            else:
                print("Incorrect Old PIN!")

        elif choice == 5:

            print("Thank You for Using ATM!")
            break

        else:
            print("Invalid Choice!")

else:
    print("Incorrect PIN! Access Denied.")

