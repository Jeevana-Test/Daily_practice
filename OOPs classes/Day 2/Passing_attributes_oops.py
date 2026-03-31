"""passing members of one class to another class"""

class employee:
    def __init__(self,id,name,salary):
        self.name=name
        self.id=id
        self.salary=salary
    def display(self):
        print("id",self.id)
        print("salary",self.salary)

class Salary:
    @staticmethod
    def salary_inc(e):
        e.salary +=100
        e.display()

e=employee(45,"ddw",8000)
Salary.salary_inc(e)