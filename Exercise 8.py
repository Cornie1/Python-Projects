#Question1
class Person:
    Person1="Bob"

p1=Person()
print(p1.Person1)
#Question2
class Person:
    def __init__(self,name):
        self.name = name
p1=Person("Bob")
print(p1.name)
#Question3
class Dog:
    def __init__(self,Bark,age):
        self.Bark = Bark
        self.age = age #question4
p1=Dog("Bark", 5)
print(p1.Bark,"hes",  p1.age, "years old")

#question5
import math
class Circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius**2
radius=2
Circle=Circle(radius)
print(Circle.area())
#Quesiton6
class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def Print_info(self):
        print(self.name,self.age)
    
    def birthday(self):
        return age+1
name="Bob"
age=20
Student=Student(name,age)
print(Student.birthday())
print
"""
class Student:
    def __init__(self, age):
        self.age = age
    def birthday(self):
        return age+1
age=18
Student=Student(age)
print(Student.birthday())
"""
#Question8
import math
class Rectangle:
    def __init__(self, radius, width):
        self.radius = radius
        self.width = width
    
    def area(self):
        return self.width * self.radius
p1=Rectangle(2, 3)
print(p1.area())
#Question9

class Triangle:
    def __init__(self, width, height, breadth):
        self.width = width
        self.height = height
        self.breadth = breadth
    def check_sides(self):
        if self.width==self.height==self.breadth:
            return True
        else:
            return False

is_Equilatril = Triangle(5, 3 , 5)
print(is_Equilatril.check_sides())
#Question10
class Car:
    def __init__(self,Make,model):
        self.model = model
        self.Make = Make
p1=Car("BMW",10324)
print(p1.model, p1.Make)