class Bank:
    def getdata(self):
        self.name = input("Enter name: ")
        self.accno = input("Enter account number: ")
        self.type = input("Enter account type: ")
        self.balance = float(input("Enter balance: "))

    def deposit(self):
        d = float(input("Enter deposit amount: "))
        self.balance = self.balance + d

    def withdraw(self):
        w = float(input("Enter withdrawal amount: "))
        if w <= self.balance:
            self.balance = self.balance - w
        else:
            print("Insufficient balance")

    def display(self):
        print("Name:", self.name)
        print("Account number:", self.accno)
        print("Account type:", self.type)
        print("Balance:", self.balance)


b = Bank()
b.getdata()
b.deposit()
b.withdraw()
b.display()

