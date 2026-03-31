""" Scenario 1 — Deduct Quantity When a Product Is Sold
"""
inventory = {"apple": 50, "banana": 30, "orange": 20}
def sell_product(product,quantity):
    if product not in inventory:
        print(f"Sorry, {product} is not available in the inventory.")
        return
    if inventory[product]<quantity:
        print(f"Sorry, we only have {inventory[product]} {product}s in stock.")
        return
    inventory[product]>=quantity
    inventory[product]-=quantity
    print(f"Sold {quantity} {product}(s). Remaining stock: {inventory[product]}")
sell_product("apple", 10)
sell_product("banana", 20)
sell_product("grape", 5)


"""add new stock to the inventory when new shipment arrives"""
def add_stock(product,quantity):
    if product not in inventory:
        inventory[product] = quantity
        print(f"Added new product: {product} → {quantity}")
    else:
        inventory[product] += quantity
        print(f"Updated {product}: new quantity = {inventory[product]}")

add_stock("grapes",29)
add_stock("apple",7)

"""Find low‑stock items (threshold based on quantity)"""
def low_stock_items(threshold):
    low_stock=[]
    for product,quantity in inventory.items():
        if quantity <threshold:
            low_stock.append(product)
    return low_stock
print(low_stock_items(35))

"""Total inventory value (quantity × price)"""
prices={"apple": 0.5, "banana": 0.3, "orange": 0.4,"grapes":0.8}
def total_inventory_value():
    total=0
    for i,j in inventory.items():
        if i in prices:
            total+=j*prices[i]
    return total
print(f"Total inventory value: ${total_inventory_value():.2f}")

"""each product value"""
def each_product_price():
    product={}
    for i,j in inventory.items():
        if i in prices:
            product[i]=j*prices[i]
    return product
print(each_product_price())
