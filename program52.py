class BankAccount:

    
    def __init__(self, account_number, name, account_type, balance):
        self.account_number = account_number
        self.name = name
        self.account_type = account_type
        self.balance = balance

    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited:", amount)
            print("Current balance:", self.balance)
        else:
            print("Invalid amount")

    
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn:", amount)
            print("Current balance:", self.balance)
        else:
            print("Insufficient balance or invalid amount")

    
    def display(self):
        print("\n--- Account Details ---")
        print("Account Number:", self.account_number)
        print("Name:", self.name)
        print("Account Type:", self.account_type)
        print("Balance:", self.balance)



acc_no = int(input("Enter account number: "))
name = input("Enter name: ")
acc_type = input("Enter account type: ")
balance = float(input("Enter initial balance: "))


b = BankAccount(acc_no, name, acc_type, balance)

b.display()


amount = float(input("\nEnter amount to deposit: "))
b.deposit(amount)


amount = float(input("\nEnter amount to withdraw: "))
b.withdraw(amount)


print("\nFinal Balance:", b.balance)
# Create objects
t1 = Time(h1, m1, s1)
t2 = Time(h2, m2, s2)

# Add two time objects
t3 = t1 + t2

print("Sum of two times:")
t3.display()
