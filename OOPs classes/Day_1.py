"""Basic of oops why it is importance: code
Reusability: Inheritance and classes allow using existing code repeatedly.
Maintainability: Modular structure makes code easier to debug and update.
Security: Encapsulation hides sensitive data Medium.
Flexibility: Polymorphism allows systems to handle diverse objects uniformly Medium
"""

class Greetings:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        print(f"my name is {self.name} and age is {self.age}")

    def city(self,palce):
        self.palce=palce
        print(f"{self.name} is from {self.palce}")
greet=Greetings("jhn",45)
prs1=greet.display()
greet.city("ottawa")

class sample:
    def __init__(self):
        self.x=10
    def modify(self):
        self.x+=1

s1=sample()
s2=sample()
s1.modify()
print(s1.x)
s2.modify()
print(s2.x)

class bird:
    wings=2
    @classmethod
    def fly(cls,name):
        print(f"{name} with wings{cls.wings}")

bird.fly("parrot")
bird.wings=3
bird.fly("sparrow")

class calculate:
    @staticmethod
    def add(a,b):
        return a+b

print()

class ne