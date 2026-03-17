#augments
def function(fname,lname):
    print(fname+" "+lname)

function("sam","chetty")

#
def function(*students):
    print("student name is " + students[2])

function("Ton", "sam","jason")

def function(student3,student2,student1):
    print("studen name is "+ student3)

function(student3="Tiaan", student2="kyle", student1="Same")

def function(**student):
    print("students last name is "+ student["lname"])

function(fname="kyle",lname="Botha")


def function(country="South africa"):
    print("i am from "+ country)

function("India")
function("China")
function()
function("Brazil")

def function(food):
    for x in food:
        print(x)

fruits=["apple","banana","orange","pear"]
function(fruits)

def my_function(x):
    return 5*x

print(my_function(3))
print(my_function(2))
print(my_function(6))


def my_function(x, /):
    print(x)

my_function(7)

def my_function(a,b,/,*,c,d):
    print(a+b+c+d)

my_function(5,6,c=2,d=9)


def Evennum(num):
    print(num)
    if num==2:
        return num
    else:
        return Evennum(num-2)
Evennum(10)
