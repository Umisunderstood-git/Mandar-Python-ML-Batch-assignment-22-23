class Bankaccount():
    ROI=10.5
    def __init__(self,hname,amt):
        self.hname=hname
        self.balance=amt

    def display(self):
        print(f"Account holder name: {self.hname}\nBalance: {self.balance}")
    
    def withdraw(self,pm1):
        if self.balance>=pm1:
            self.balance=self.balance-pm1
        else:
            print("Insufficient balance")

    def deposit(self,pm1):
        self.balance=self.balance+pm1
    
    def CalculateInterest(self):
        Interest=(Bankaccount.ROI*self.balance)/100
        
        return Interest




obj1=Bankaccount("Mandar Tambe",10000)
obj1.display()
obj1.withdraw(5000)
obj1.deposit(1000)
Interest=obj1.CalculateInterest()
obj1.display()
print(Interest)



