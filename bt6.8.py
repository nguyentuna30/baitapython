class Bank:
    Account_type = "Savings"
    location = "Guntur"

    def __init__(self, name, Account_Number, balance):
        self.name = name
        self.Account_Number = Account_Number
        self.balance = balance

    def __repr__(self):
        print("Welcome to the SBI ATM Machine")
        print("--------------------------------")
        pin = int(input("Please enter your pin number: "))

        if pin == 123:
            self.Account()
        else:
            print("Pin Incorrect. Please try again")
            self.Error()

        return f"{self.name} {self.Account_Number}"

    def Error(self):
        pin = int(input("Please enter your pin number again: "))
        if pin == 123:
            self.Account()
        else:
            print("Pin Incorrect. Try again!")
            self.Error()

    def Account(self):
        print("""
1) Balance
2) Withdraw
3) Deposit
4) Exit
""")
        option = int(input("Please enter your choice: "))

        if option == 1:
            self.Balance()
        elif option == 2:
            self.Withdraw()
        elif option == 3:
            self.Deposit()
        elif option == 4:
            self.Exit()
        else:
            print("Invalid choice!")
            self.Account()

    def Balance(self):
        print("Balance:", self.balance)
        self.Account()

    def Withdraw(self):
        w = int(input("Please Enter Desired amount: "))
        if self.balance > 0 and self.balance >= w:
            self.balance -= w
            print("Your transaction is successful!")
            print("Your Balance:", self.balance)
        else:
            print("Your transaction is cancelled due to:")
            print("Amount is not sufficient in your account")
        self.Account()

    def Deposit(self):
        d = int(input("Please Enter Desired amount: "))
        self.balance += d
        print("Your transaction is successful!")
        print("Balance:", self.balance)
        self.Account()

    def Exit(self):
        print("Exit")
        exit()


# -------- Chạy thử --------
t1 = Bank("Mahesh", 1453210145, 5000)
print(t1)
