class ShoppingCart:
    tax_rate=0.13
    def __init__(self,user_name):
        self.user_name=user_name
        self.items=[]


    def add_item(self,name,price):

        self.items.append({"name":name,"price":price})

    def remove_item(self,name):
        for key in self.items:
            if key['name']==name:
                self.items.remove(key)
                return f"{name} item removed"
        return "item not found"

    def add_ietems_total(self,items_list):
        total=0
        for item in self.items_list:
            self.items.append({'name':name,"price":price})
            total+=price
        total_with_tax=total*(1+ShoppingCart.tax_rate)

        return total_with_tax

    def display(self):
        print(f"{self.user_name},products added to the cart{self.items}")

    @classmethod
    def update_tax_rate(cls,new_tax):
        cls.tax_rate=new_tax
        return new_tax

    @staticmethod
    def is_valid_product_id(product_id):
        if len(product_id) !=6:
            return "invalid"
        if not product_id.isdigit():
            return "inavalid"

        return "valid"

cart1=ShoppingCart("jeeva")
cart2=ShoppingCart("thej")
cart1.add_item("milk",90)
cart1.add_item("bread",90)
cart1.add_item("rice",300)
cart1.add_item("mango",300)
cart2.add_item("fish",100)
cart2.add_item("oranges",200)
print(cart1.remove_item("milk"))
cart1.display()
cart1.update_tax_rate(4)
print(cart1.calculate_total())