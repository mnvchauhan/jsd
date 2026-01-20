# class Car:
#     def __init__(self,brand,model,price):
#         self.brand = brand
#         self.model = model
#         self.__price = price
        
#     def get_name(self):
#         return f"{self.__price}"
    

# class Car_ev(Car):
#     def __init__(self, brand, model, price,battery):
#         super().__init__(brand, model, price)
#         self.battery = battery 
    
#     def Fullname(self):
#         return f"{self.brand} {self.model} {self.price} {self.battery} "

# a = Car_ev("tesla","s",1234567,"80kwh")
# print(a.get_name())

class Name:
    def marry(self):
        print("arng")

class Name1(Name):
    def marry(self):
        print("Apni Marji ")

obj = Name1()
obj.marry()

