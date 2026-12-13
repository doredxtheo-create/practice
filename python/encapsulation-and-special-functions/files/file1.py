# class Myclass():
#     __ajsiduhajsduyhdjsah = 8127389172983
#     def __PrivateMethod(self):
#         print("I Am Inside MyClass..")
        
#     def hello(self):
#         print("Private Variable Valsue Is: ", Myclass.__ajsiduhajsduyhdjsah)
        
# kajshd = Myclass()
# kajshd.hello()
# kajshd.__PrivateMethod()

# class Computer:
#     def __init__(self):
#         self.__maxprice = 900
        
#     def sell(self):
#         print("Selling Price: {}".format(self.__maxprice))
        
#     def setMaxPrice(self, price):
#         self.__maxprice = price
        
# d = Computer()
# d.sell()

# d.__maxprice = 1000
# d.sell()


# class Point:
#     def __init__(self, x, y):
#         self.__x = x
#         self.__y = y
        
#     def __str__(self):
#         return"({},{})".format(self.__x, self.__y)
    
# p1 = Point(187391273, 173127213)
# print(p1)

class ChocolateBox:
    __chocolates = 100
    
    def Show_ChocoLates(self):
        print("Displaying Chocolates: ", ChocolateBox.__chocolates)
        
# Object For The Class

c = ChocolateBox()
c.Show_ChocoLates()