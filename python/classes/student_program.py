
# Class 1

# class Student:
#     grade = 10
#     print("Herro, I am a Student in Grade",grade)
    
# leg = Student()

# Class 2


# class Vehicle:
#     def __init__(self, make, model):
#         self.make = make
#         self.model = model

#     def display_info(self):
#         print(f"Vehicle Make: {self.make}, Model: {self.model}")

# object_0 = Vehicle("Toyota", "Camry")

# object_0.display_info()

# object_1 = Vehicle("Honda", "Civic")
# object_1.display_info()

#Using Init Name Pizza_slices Store them in a stance attribute and then print the number of slices in the pizza
class StudentClass:
    def __init__(self, name, pizza_slices, subjects):
        self.name = name
        self.pizza_slices = pizza_slices
        self.subjects = subjects

    def display_info(self):
        print(f"Student Name: {self.name}, Pizza Slices: {self.pizza_slices}, Subjects: {', '.join(self.subjects)}")
object_2 = StudentClass("John", 8, ["Math", "Science"])

object_3 = StudentClass("Alice", 12, ["English", "History"])

object_2.display_info()
object_3.display_info()
