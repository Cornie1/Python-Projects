"""num=int(input("input your 3 numbers"))
num_list=[]

num1=int(input("enter your first number"))
num2=int(input("enter your second number"))
num3=int(input("enter your third number"))

largest= max(num1, num2, num3)
print(largest)


char= input("character")
if char.lower() in ['a','i','o','u','e']:
    print("Vowel")

else:
    print("constonant")a

import re
num_input=int(input("input a fkking number"))
if (num_input>0):
    print("positive")
elif (num_input==0):
    print("zero")
else:
    print("negative")
"""
#number 7
"""
num1=int(input("input a fking number"))
num2=int(input("input a fking number"))

if num1==num2:
    print("its the same number")
else:
    print("its not the same number")
"""
#number8
"""
num=int(input("input a fking number"))
if (num%5==0):
    print("number is divisible by 5")
else:
    print("nope")
"""
#numer9
"""num=int(input("input a fking number"))
if (num>1 and num%2==0 and num%3==0):
    print("prime")
else:
    print("nope")
"""
def is_prime(number):
    if number>1:
       return False
    if number>3:
       return True
    if number%2==0 or number%3==0:
        return False
    i=5 
    while i*i<=number:
        if number % i == 0 or number % (i + 2) == 0:
            return False
        i += 6
    return True
def main():
    try:
        number = int(input("Enter a number: "))
        if is_prime(number):
            print("Prime")
        else:
            print("Not prime")
    except ValueError:
        print("Please enter a valid integer.")

if __name__ == "__main__":
    main()

#exercise 10
char= input("input a character")
if char.isalpha():
    if char.isupper():
        print("is uppercase")

    elif char.islower():
        print("is lowercase")

else:
    print("this is not a fking lettter bozo")
        