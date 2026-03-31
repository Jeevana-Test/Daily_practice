class BankAccount:

    def __init__(self,name,acc_number,balance):
        self.name=name
        self.acc_number=acc_number
        self.balance=balance

    def deposit(self,amount):
        if amount<=0:
            return "negative amount"
        self.balance+=amount
        return self.balance
    def withdraw(self,amount):
        if amount>self.balance:
            return "insuffcient funds"
        if amount<=0:
            return "invalid amount"
        self.balance-=amount
        return self.balance
    def show_balance(self):
        print(f"{self.name} {self.acc_number} and balance is {self.balance}")

    def transfer(self,other_account,amount):
        if not isinstance(other_account,BankAccount):
            return "invalid Account"

        if amount<=0:
            return "invalid funds"
        if amount >self.balance:
            return "insuffcient funds"
        self.balance-=amount
        other_account.balance+=amount
        return "Transfer Successful"

    @staticmethod
    def is_valid_amount(amount):
        return amount >0


ep1=BankAccount("RAM",7865,9000)
ep2=BankAccount("sita",8978,6777)
ep1.is_valid_amount(900)
print(ep1.deposit(900))
print(ep1.withdraw(2000))
print(ep1.withdraw(50000))
ep1.show_balance()
ep2.show_balance()
print(ep1.is_valid_amount(-7))
print(ep1.balance)
print(ep2.balance)
print(ep1.transfer(90232,900))
print(ep1.balance)
print(ep2.balance)



"""transfer() is an instance method becauseit needs the sender object’s state through self.balance and updates account objects involved in that transfer.
is_valid_amount() is a static method because it only validates input and does not depend on any object state or class state.

In ep1.transfer(ep2, 900), ep1.balance decreases by 900 and ep2.balance increases by 900.

If ep1.transfer(ep3, 1000) is called, ep2.balance remains unchanged because ep2 is not part of the transfer.

One static validation method is useful because it avoids duplicate logic and keeps validation consistent in multiple methods."""

"""using the static"""

class BankAccount:

    def __init__(self,name,acc_number,balance):
        self.name=name
        self.acc_number=acc_number
        self.balance=balance

    @staticmethod
    def is_valid(amount):
        return amount >0

    def deposit(self,amount):
        if not BankAccount.is_valid(amount):
            return "invalid"
    def withdraw(self,amount):
        if not BankAccount.is_valid(amount):
            return 'inavalid'
e1=BankAccount("yu",909080,8999)
print(e1.deposit(0))
