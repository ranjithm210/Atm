class Account:
    def __init__(self, name, acc_no, balance):
        self.name = name
        self.acc_no = acc_no
        self.balance = balance
        self.pin = None
        self.transactions = []
        
    def deposit(self, amount):
        if amount % 100 == 0:
            self.balance += amount
    def withdrawal(self, amount):
        if amount <= self.balance:
            self.balance -= amount

        
