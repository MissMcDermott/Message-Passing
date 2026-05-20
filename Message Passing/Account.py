
class Account:
    def __init__(self, balance):
        self.balance = balance
    


    def transfer(self, account, amount):
        self.balance = self.balance - amount
        account.balance = account.balance + amount
    
    def checkBalance(self):
        print(f"Your balance is {self.balance}")




alice = Account(500)
bob = Account(700)

bob.transfer(alice, 300)

alice.checkBalance()
bob.checkBalance()