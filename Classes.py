class car:
    car1="BMW"

p1=car()
print(p1.car1)
####################
class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
p1=person("Kyle", 45)
print(p1.name)
print(p1.age) 
###########################
class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age #will give error code without this cause we didnt specificy age but i did anyway :)
    def __str__(self):
        return f"{self.name} ({self.age})"
        
p1= person("Kyle", 45)
print(p1)
#functions
####################
class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def myfunction(self):
        print("hello my name is "+self.name)

p1 = person("Kyle",45)
p1.myfunction()
###############################
#Doesnt have to be exact same? for function and statement 
class person:
    def __init__(myobject,name,age):
        myobject.name = name
        myobject.age = age

    def myfunction(oj):
        print("hello my name is "+oj.name)

p1 = person("Kyle",45)
p1.myfunction()
######################
#changing a propertie
class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def myfunction(self):
        print("hello my name is "+self.name)

p1 = person("Kyle",45)
p1.age = 25
p1.myfunction()
print(p1.age)
###########
#deleting an object
class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def myfunction(self):
        print("hello my name is "+self.name)

p1 = person("Kyle",45)
del p1.age #<-----
p1.myfunction()
print(p1.age)
      