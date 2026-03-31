"""Write a Python function to flatten a nested list.
Example:
Input:
[1, [2, 3], [4, [5, 6]], 7]
Output:
[1, 2, 3, 4, 5, 6, 7]
Constraints:
- Must use recursion
- No itertools
- No list comprehensions

"""
def nested_list(lst):
    new=[]
    for i in lst:
        if isinstance(i,list):
            inner=nested_list(i)
            for element in inner:
                new.append(element)
        else:
            new.append(i)
    return new
nested = [1, [2, 3], [4, [5, 6]], 7]
print(nested_list(nested))
"""Design a Python class called BankAccount with the following features:
Requirements
- Attributes:
- owner
- balance (default = 0)
- Methods:
- deposit(amount)
- withdraw(amount)
- get_balance()
- Prevent withdrawal if balance is insufficient
- Raise an exception for invalid amounts (negative or zero)
"""
class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance

    def deposit(self,amount):
        if amount <1 and amount <0:
            return "invalid amount"
        self.balance+=amount
        return self.balance
    def withdraw(self,amount):
        if amount>=self.balance:
            return "insuffcient fund"
        self.balance -=amount
        return self.balance
    def get_details(self):
        print(f"{self.balance}")

e1=BankAccount("jk")
print(e1.deposit(200))
print(e1.deposit(-1))
print(e1.withdraw(200))

