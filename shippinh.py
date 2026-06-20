class ShoppingCart:
     def __init__(self):
        self.__totsl=0
    def add_item(self,price):
        if price>0:
            self.__total+=price
    def remove_item(self,price):
        if price<= self.__total:
            self._total-=price
    def apply_discount(self,percent):
        if self.__total>1000:
            self.__total-=(self.__total*percent/100)
    def get_total(self):
        return self.__total

n=int(input())
cart=ShoppingCart()
for _ in range(n):
    price=float(input())
    cart.add_item(price)
remove_price=float(input())
cart.remove_item(remove_price)
discount=float(input())
cart.apply_discount()
print(cart.get_total())