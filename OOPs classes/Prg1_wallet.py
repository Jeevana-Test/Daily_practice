class Wallet:
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance
# """balance is an instance variable because it represents the current state
# of each wallet object.
# amount should be a local method variable because it is just an input for
# one transaction.
# Storing transaction input as object state is unnecessary unless the design
# specifically wants transaction history."""
    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            return self.balance
        return "Inavalid amount"

    def withdraw(self,amount):
        if amount <=0:
            return "invalid amount"
        if amount>self.balance:
            return "insuffcent Balance"
        self.balance-=amount
        return self.balance

    def show_balance(self):
        return f"{self.owner} has amout {self.balance}"

wall=Wallet("kv",80000)
print(wall.deposit(400))
print(wall.deposit(0))
print(wall.withdraw(-1))
print(wall.withdraw(86600))
print(wall.withdraw(600))
print(wall.show_balance())


class EmployeeAccount:
    company_name="ABC"

    def __init__(self,emp_name,sal):
        self.emp_name=emp_name
        self.sal=sal

    def give_bonus(self,bonus):
        if bonus<=1:
            return "invalid data"
        self.sal+=bonus
        return self.sal
    def display_details(self):
        print(f"{self.emp_name} and his salary is {self.sal} working for {self.company_name}")
emp1=EmployeeAccount("YU",7000)
EMP2=EmployeeAccount("iui",90000)
emp1.give_bonus(10000)
emp1.display_details()
emp1.company_name="the"
EMP2.give_bonus(-9)
EMP2.display_details()
emp1.display_details()

class Test:
    count = 0

    @staticmethod
    def add():
        Test.count += 1
        print(Test.count)

t1 = Test()
t2 = Test()
t3 = Test()
print(Test.count)
print(t1.count)

