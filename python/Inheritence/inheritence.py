# class Father:
#     def car(self):
#         print("My Father has a BMW")
        
# class Son(Father):
#     def bike(self):
#         print("My Son has a Yamaha")
#         super().car()  

# s=Son()

# s1=Son()

# s.car()
# s1.bike()

# # Assessment 2

# class Vehicle:

#     def __init__(self, name, max_speed, mileage):
#         self.name = name
#         self.max_speed = max_speed
#         self.mileage = mileage

# class Bus(Vehicle):
#     pass

# School_bus = Bus("School Volvo", 180, 12)
# print("Vehicle Name:", School_bus.name, "Speed:", School_bus.max_speed, "Mileage:", School_bus.mileage)


# # I Am 2 Steps Ahead, OKAY

class Person():
    def __init__(self,name,idnumber):
        self.name = name
        self.idnumber = idnumber
    def display(self):
        print(self.name)
        print(self.idnumber)
        
class Empoyee(Person):
    def __init__(self,name,idnumber,salary,post):
        self.salary = salary
        self.post = post
        
        Person.__init__(self,name,idnumber)
        
a = Empoyee("Shahi", 82378747238, 100000, "Intern")
a.display()

print(issubclass(Empoyee, Person))
