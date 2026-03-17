#Question1
def GreetFunction(greet):
    print(greet)
GreetFunction(greet="hellow, World!")
#Question2^^^^^^^^^^^

#Question3
def Add_numbers(a,b):
    print(a+b)
Add_numbers(a=4,b=2)


#Question4
def add_numbers(*num): 
    Total = sum(num)
    print("The sum is ", Total)

add_numbers(2,3,51,2,5,6)

#Question5
def Find_max(*numbers):
    print(max(numbers))

Find_max(123,15,6,72,9)

#Question6
def Greet_user(*name):
    print("Hello",name[2])

Greet_user("Kyle","Aaron","Tyler")

#question7
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

numbers_to_test = [5]
for num in numbers_to_test:
    print(f"{num} is {factorial(num)}")

#question8
def power(x,n=2):
    if x==0:
        return 0
    else:
        return x**n
print(power(x=5,n=2))

#question9
def average(numbers):
    return sum(numbers) / len(numbers)
print(average(numbers=[121,3,5,7,2,12]))


def average(numbers):
    a=sum(numbers) 
numbers=[81,124,6,2,7,3]



#Question10
def multiply(a, b):
    return a*b
print(multiply(2,5))

def my_function(x):
    if x > 0:
        return "positive"
    elif < 0:
        return "negative"
    else:
        return "zero"
result=my_function(5)
print(result)