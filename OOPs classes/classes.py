class Student:
    school = "ABC School"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

s1 = Student("Ram", 90)
s2 = Student("Sita", 95)
print(s1.name)
print(s1.school)
s1.school="xyz"
print(s1.school)
Student.school="rt"
print(s1.school)


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

e1 = Employee("Ram", 50000)
e2 = Employee("Sita", 60000)

e1.salary = 70000

print(e1.salary)
print(e2.salary)

class Pen:
    def __init__(self, color):
        self.color = color
        self.color = "Red"

p1 = Pen("Blue")
print(p1.color)