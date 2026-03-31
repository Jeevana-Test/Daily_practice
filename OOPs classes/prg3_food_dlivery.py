class FoodDeliveryOrder:
    delivery_charge=40

    def __init__(self,customer_name,restaurant,order_total):
        self.customer_name=customer_name
        self.restaurant=restaurant
        self.order_total=order_total
    @staticmethod
    def is_valid_amount(amount):
        return amount>0

    def add_delivery_charge(self):
        self.order_total+=self.delivery_charge
        return self.order_total
    def apply_discount(self):
        if self.order_total>400:
            self.order_total-=self.order_total*10/100
        return self.order_total
    @classmethod
    def change_delivery_charge(cls,new_charge):
        cls.delivery_charge=new_charge
        return cls.delivery_charge

    def display_details(self):
        print(f"{self.delivery_charge} and {self.order_total}")

o1=FoodDeliveryOrder("ufs","kfc",500)
o2=FoodDeliveryOrder("yux","uwew",300)
print(o1.change_delivery_charge(79))
print(o2.add_delivery_charge())
print(o2.delivery_charge)


class car:
    wheel_count=4

    def __init__(self,brand,price):
        self.brand=brand
        self.price=price

    def show_details(self):
        print(f"{self.brand},{self.price} {self.wheel_count}")
car1=car("ford",56000)
car1.show_details()
print(car1.wheel_count)

class Car:
    wheels=4
    def __init__(self,name,amount):
        self.name=name
        self.amount=amount

    @staticmethod
    def is_valid_emai(email):
        return "@" in email

    @classmethod
    def change_wheel(cls,change_value):
        cls.wheels=change_value
        return change_value

c1=Car("uiio",9000)



