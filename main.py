# Banking Program
import time
import os

def show_balance(balance):
    os.system('cls')
    print(f'Your balance is ${balance:.2f}\n')

def deposit():
    amount = float(input("How much is the deposit? "))
    
    if amount < 0:
        print("That's not a valid amount")
        return 0
    else:
        os.system('cls')
        return amount

def withdraw(balance):
    remove = float(input("How much do you want to withdraw? "))
    
    if remove < 0 or remove > balance:
        print("That's not a valid withdraw")
        return 0
    else:
        os.system('cls')
        return remove
    
def main():
    balance = 0
    is_runnig = True

    while is_runnig:
        print("\nBanking Program")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance += deposit()
        elif choice == '3':
            balance -= withdraw(balance)
        elif choice == '4':
            print("Program Clossing")
            is_runnig = False

        else:
            os.system('cls')
            print("Invalid Answer.")

if __name__ == '__main__':
    main()