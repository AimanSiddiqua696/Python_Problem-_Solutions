# CREATE ACCOUNT CLASS WITH 2 ATTRIBUTES - BALANCE AND ACCOUNT NUMBER.
# CREATE METHODS FOR DEBIT,CREDIT AND PRINTING THE BALANCE
# class Account:
#     def __init__(self,balance,account_number):
#         self.balance=balance
#         self.account_number=account_number
#     def get_debit(self):
#         print("debit:",self.balance)
#     def get_credit(self):
#         print("credit",self.balance)
#     def get_printing(self):
#         print("printing",self.balance)
# s1=Account(1000000,7836480374)
# s1.get_debit()
# s1.get_credit()
# s1.get_printing()
# CODE WRITTEN BY MY THINKING
class Account:
    def __init__(self,balance,account_number):
        self.balance=balance
        self.account_number=account_number
    def get_debit(self):
        a=int(input("Enter your debit:"))
        diff=self.balance-a
        print("debit:",diff)
    def get_credit(self):
        b=int(input("Enter your credit:"))
        sum=self.balance+b
        print("credit",sum)
    def get_printing(self):
        print("printing",self.balance)
s1=Account(10000,78364)
print(s1.balance)
print(s1.account_number)
s1.get_debit()
s1.get_credit()
s1.get_printing()
# MORE PROFESSSIONAL WAY
class Account:
    def __init__(self,bal,acc):
        self.balance=bal
        self.account_no=acc
    def debit(self,amount):
        self.balance -=amount
        print("Rs.",amount,"was debited")
        # now we can call our function here(self.get_balance)
        print("total balance=",self.get_balance()) #remaining balance shows
    def credit(self,amount):
        self.balance +=amount
        print("Rs.",amount,"was credited")
        print("total balance=",self.get_balance())
    def get_balance(self):
        return self.balance
acc1=Account(10000,12345)
acc1.debit(1000) #val of amount parameter
acc1.credit(500)
acc1.credit(40000)
acc1.debit(10000)     