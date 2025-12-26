class Order:
    
    def __init__(self,item,price):
        self.item = item
        self.price = price

    def __gt__(self, order2):
        return self.price > order2.price

order1 = Order(input("Enter item 1 name: "), int(input("Enter item 1 price: ")))
order2 = Order(input("Enter item 2 name: "), int(input("Enter item 2 price: ")))

print(order1 > order2)  
