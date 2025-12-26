class Account:
    
    def __init__(self,account_number,balance):
        self.balance=balance
        self.account_number=account_number
        
    def debit(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print("debited:",amount)
        else:
            print("insufficient balance")
            
    def credit(self,amount):
        self.balance+=amount
        print("credited:",amount)
    
    def get_balance(self):
        print("your account number is:",self.account_number,"current balance is:",self.balance)

a1=Account("12345",10000)    
a1.debit(500)
a1.credit(2000)
a1.get_balance()   