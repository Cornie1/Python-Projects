import random #For RNG WOOO

class InsufficientFundsError(Exception):
    pass

from datetime import datetime

class ATM:
    def __init__(self):
        self.balance = random.uniform(100, 10000)  #Random Number generated for balance, CUASE IDFK 
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount 
        self.transactions.append(f"Deposit: {amount}") #Deposit function
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError("Insufficient funds") #If you are too broke it displays this when you wanna take out money
        self.balance -= amount
        self.transactions.append(f"Withdrawal: {amount}") #For withdrawel
        return self.balance

    def get_balance(self):
        return self.balance #Return Statement what else do i put here for comments
    
    #TO CHECK A FILE BRUH
    def process_transactions(self, transactions):
        try:
            with open(transactions, 'r') as file:
                for line in file:
                    try:
                        command, amount_str = line.strip().split()
                        amount = float(amount_str)
                        if command == 'deposit':
                            self.deposit(amount)
                            print(f"Deposited ${amount}. New balance: ${self.get_balance()}")
                        elif command == 'withdraw':
                            self.withdraw(amount)
                            print(f"Withdrawn ${amount}. New balance: ${self.get_balance()}")
                        else:
                            print("Invalid transaction command:", command) #If the command isnt there
                    except ValueError:
                        print("Error: Invalid transaction format") #if the values dont match the commands specified
                    except InsufficientFundsError as e:
                        print(f"Error: {e}") #if you dont have enough funds for the withdrawel command
        except FileNotFoundError:
            print("Error: File not found") #if there is no file BOZO


    def write_transactions_to_file(self, filename): #this is to write the file 
        with open(filename, 'w') as file:
            for transaction in self.transactions:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                file.write(f"{timestamp} - {transaction}\n")


atm = ATM()
atm.process_transactions("transactions.txt")
#Menu that i made for no reason idk if i had to make a menu but i did.
def main():
    atm = ATM()

    while True:
        print("\nATM Menu:") #the list i guess
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            print(f"Your current  is: ${atm.get_balance()}") #To check how broke you are

        elif choice == '2':
            amount = float(input("Enter the amount to deposit: $"))
            atm.deposit(amount)
            print(f"${amount} deposited successfully. Your new balance is: ${atm.get_balance()}") #using the deposit function from above

        elif choice == '3':
            amount = float(input("Enter the amount to withdraw: $"))
            try:
                atm.withdraw(amount)
                print(f"${amount} withdrawn successfully. Your new balance is: ${atm.get_balance()}") #Using the withdrawel statement above
            except InsufficientFundsError as e:
                print(f"Error: {e}")

        elif choice == '4':
            RandomName= random.randint(1,999999) #to make the filename have a random number at the end otherwise when you run the code again it writes a new file over the previous
            atm.write_transactions_to_file(f"all_transactions_{RandomName}.txt") #for the writing of a file
            print("Sho for using the ATM. Peace!")
            break #exit statement bruh

        else:
            print("BRUH, Please use a number from 1 to 4.") #A Fail safe for if dont know the number 1 2 3 and 4

if __name__ == "__main__":
    main()
