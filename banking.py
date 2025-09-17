
class Details:
    def __init__(self,name,account_no,balance):
            self.name=name
            self.account_no=account_no
            self.balance=balance


    def details_deposit(self,newdeposit):
            self.newdeposite=newdeposit
            self.balance=self.balance+self.newdeposite
    def details_debit(self,newwithdraw):
            self.debit=newwithdraw
            if self.debit > self.balance:
                print("no enough balance")
            else:
                self.balance=self.balance-newwithdraw
    def update_details(self):
        print(f"account holder {self.name}  account no {self.account_no}     balance {self.balance}")

obj=Details("raees","11223344556677",50000)
# obj.update_details()
# obj. details_deposit(7)
obj. details_debit(100000)

obj.update_details()


# o/p

# no enough balance
# account holder raees  account no 11223344556677     balance 50000
