class atm:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def check_balance(self):
        print(f"Hello {self.name}, your current balance is ₹{self.balance}")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully")
        else:
            print("Enter a valid amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid amount")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully")

user = atm("Bala Prasanna", 10000)

while True:
    choice = input("\n1 - Check Balance\n2 - Deposit\n3 - Withdraw\n4 - Exit\nEnter choice: ")

    if choice == '1':
        user.check_balance()
    elif choice == '2':
        amount = int(input("Enter amount to deposit: "))
        user.deposit(amount)
    elif choice == '3':
        amount = int(input("Enter amount to withdraw: "))
        user.withdraw(amount)
    elif choice == '4':
        print("Thank you for using the ATM. Goodbye!")
        break
    else:
        print("Invalid choice, please try again.")
